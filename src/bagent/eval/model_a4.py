"""Kokeilu A4 (ennalta kirjattu: docs/experiments/model_a4.md, 2026-12-20): ottelutiheys.

Aikainen terävä katteeton todennäköisyys korjataan lepopäivä- ja eurooppapelipiirteillä log-asteikolla.
Kohde = katteeton terävä sulkeutuva todennäköisyys. Kuusi pääsarjaa yhdessä.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

from bagent.config import RAW_DIR, ROOT, settings
from bagent.eval import backtest as bt
from bagent.eval.model_a3 import cluster_lb
from bagent.eval.phase3 import COLS, market
from bagent.log.forecast_log import git_commit
from bagent.models import pooling as pl

LEAGUES = ["EPL", "BUNDESLIGA", "LALIGA", "SERIEA", "LIGUE1", "EREDIVISIE"]
TM_LEAGUE = {"EPL": "GB1", "BUNDESLIGA": "L1", "LALIGA": "ES1", "SERIEA": "IT1", "LIGUE1": "FR1", "EREDIVISIE": "NL1"}
EUROPE = {"CL", "CLQ", "EL", "ELQ", "UCOL", "ECLQ", "USC"}
TM_DIR = RAW_DIR / "transfermarkt"
N_PAIRS = 2
FAMILY_ALPHA = 0.0125  # A4:n virhebudjetti (puolet A3:sta)
N_BOOT = 2000
FEATURES = ["rest", "prev_europe", "next_big"]


# ---------- data ----------

def load_tm() -> pd.DataFrame:
    g = pd.read_csv(TM_DIR / "games.csv.gz", parse_dates=["date"])
    return g[g["competition_type"] != "national_team_competition"]


def map_clubs(con, tm: pd.DataFrame) -> tuple[dict[int, str], pd.DataFrame]:
    """Transfermarktin seura-id -> projektin team_id sarjaotteluiden avulla (sama päivä + sama tulos)."""
    ours = con.execute(f"""
        SELECT m.league, m.home_id, m.away_id, r.home_goals, r.away_goals,
               CAST(timezone('Europe/London', m.kickoff_utc) AS DATE) AS d
        FROM matches m JOIN results r USING (match_id)
        WHERE m.league IN ({", ".join(f"'{x}'" for x in LEAGUES)})""").df()
    ours["d"] = pd.to_datetime(ours["d"])
    votes = []
    for lg, comp in TM_LEAGUE.items():
        t = tm[tm["competition_id"] == comp]
        o = ours[ours["league"] == lg]
        for shift in (0, -1, 1):  # aikavyöhyke voi siirtää päivää
            j = t.assign(d=t["date"] + pd.Timedelta(days=shift)).merge(
                o, left_on=["d", "home_club_goals", "away_club_goals"], right_on=["d", "home_goals", "away_goals"])
            votes.append(pd.DataFrame({"tm": j["home_club_id"], "team": j["home_id"], "w": 1.0 if shift == 0 else 0.3}))
            votes.append(pd.DataFrame({"tm": j["away_club_id"], "team": j["away_id"], "w": 1.0 if shift == 0 else 0.3}))
    v = pd.concat(votes).groupby(["tm", "team"])["w"].sum().reset_index()
    v["share"] = v["w"] / v.groupby("tm")["w"].transform("sum")
    best = v.sort_values("w", ascending=False).drop_duplicates("tm")
    best = best[best["share"] >= 0.6]
    best = best.sort_values("w", ascending=False).drop_duplicates("team")  # yksi seura per joukkue
    return dict(zip(best["tm"].astype(int), best["team"])), best


def fixtures(con, tm: pd.DataFrame, cmap: dict[int, str]) -> pd.DataFrame:
    """Joukkueen kaikki ottelut: sarjat projektin kannasta, cupit ja Eurooppa Transfermarktista."""
    lg = con.execute("""
        SELECT CAST(timezone('Europe/London', kickoff_utc) AS DATE) AS d, home_id AS team FROM matches
        UNION ALL
        SELECT CAST(timezone('Europe/London', kickoff_utc) AS DATE), away_id FROM matches""").df()
    lg["d"] = pd.to_datetime(lg["d"])
    lg["kind"] = "league"
    x = tm[tm["competition_type"] != "domestic_league"]
    rows = []
    for side in ("home_club_id", "away_club_id"):
        y = x[x[side].isin(cmap)]
        rows.append(pd.DataFrame({"d": y["date"], "team": y[side].map(cmap),
                                  "kind": np.where(y["competition_id"].isin(EUROPE), "europe", "cup")}))
    f = pd.concat([lg] + rows, ignore_index=True)
    return f.drop_duplicates(["d", "team", "kind"]).sort_values(["team", "d"]).reset_index(drop=True)


def team_features(fx: pd.DataFrame, team: pd.Series, d: pd.Series) -> pd.DataFrame:
    """Lepopäivät (2–8), edellinen eurooppapeli, seuraava eurooppa/cup 2–4 päivän sisällä."""
    out = np.zeros((len(team), 3))
    by = {t: g for t, g in fx.groupby("team")}
    for i, (t, day) in enumerate(zip(team.to_numpy(), d.to_numpy())):
        g = by.get(t)
        rest, prev_eu, nxt = 8.0, 0.0, 0.0
        if g is not None:
            ds = g["d"].to_numpy()
            k = np.searchsorted(ds, day)  # ds[k-1] < day
            if k > 0:
                rest = float(np.clip((day - ds[k - 1]) / np.timedelta64(1, "D"), 2, 8))
                prev_eu = float(g["kind"].to_numpy()[k - 1] == "europe")
            k2 = np.searchsorted(ds, day, side="right")
            if k2 < len(ds):
                gap = (ds[k2] - day) / np.timedelta64(1, "D")
                nxt = float(gap <= 4 and g["kind"].to_numpy()[k2] in ("europe", "cup"))
        out[i] = (rest, prev_eu, nxt)
    return pd.DataFrame(out, columns=FEATURES, index=team.index)


def features(frame: pd.DataFrame, fx: pd.DataFrame) -> pd.DataFrame:
    d = pd.to_datetime(frame["kickoff_utc"]).dt.tz_convert("Europe/London").dt.tz_localize(None).dt.normalize()
    h = team_features(fx, frame["home_id"], d)
    a = team_features(fx, frame["away_id"], d)
    diff = (h - a).add_prefix("d_")
    tot = (h + a).add_prefix("s_")
    return pd.concat([frame[["match_id"]], diff, tot], axis=1).set_index("match_id")


# ---------- malli ----------

def adjust(E: np.ndarray, X: np.ndarray, b: np.ndarray, mkt: str) -> np.ndarray:
    z = np.log(np.clip(E, pl.EPS, 1)).copy()
    s = X @ b
    if mkt == "1x2":
        z[:, 0] += s
        z[:, 2] -= s
    else:
        z[:, 0] += s
    z -= z.max(1, keepdims=True)
    p = np.exp(z)
    return p / p.sum(1, keepdims=True)


def fit(E: np.ndarray, X: np.ndarray, C: np.ndarray, mkt: str) -> np.ndarray:
    r = minimize(lambda b: pl.cross_entropy(adjust(E, X, b, mkt), C), np.zeros(X.shape[1]), method="BFGS")
    return r.x


def arrays(con, frame: pd.DataFrame, feats: pd.DataFrame, mkt: str):
    e, c = market(con, frame, mkt, "early"), market(con, frame, mkt, "closing")
    ids = e.index.intersection(c.index).intersection(feats.index)
    f = frame.set_index("match_id").loc[ids]
    cols = [f"d_{k}" for k in FEATURES] if mkt == "1x2" else [f"s_{k}" for k in FEATURES]
    X = feats.loc[ids, cols].to_numpy()
    cc = COLS[mkt]
    groups = (f["season"].astype(str) + "_" + f["round"].astype(str)).to_numpy()
    Y = pl.one_hot(f[f"y_{mkt}"].to_numpy(), len(cc))
    return e.loc[ids, cc].to_numpy(), c.loc[ids, cc].to_numpy(), X, Y, groups


def _row_ce(p, t):
    return -np.sum(t * np.log(np.clip(p, pl.EPS, 1)), axis=-1)


def evaluate(con, fit_seasons, eval_seasons, feats_all, mkt, q, allow_test=False) -> dict:
    fr_fit = bt.load_frame(con, fit_seasons, leagues=LEAGUES)
    fr_ev = bt.load_frame(con, eval_seasons, leagues=LEAGUES, allow_test=allow_test)
    E_f, C_f, X_f, _, _ = arrays(con, fr_fit, feats_all, mkt)
    mu = X_f.mean(0)  # keskitys sovitusjoukon keskiarvolla: ei vakiotermiä, joka oppisi yleisen kerroinliikkeen
    b = fit(E_f, X_f - mu, C_f, mkt)
    E, C, X, Y, g = arrays(con, fr_ev, feats_all, mkt)
    X = X - mu
    P = adjust(E, X, b, mkt)
    gain = 1000 * (_row_ce(E, C) - _row_ce(P, C))
    lo, hi = cluster_lb(gain, g, q, n_boot=N_BOOT)
    gain_y = 1000 * (_row_ce(E, Y) - _row_ce(P, Y))
    return {"markkina": mkt, "n": len(E), **{f"β {k}": v for k, v in zip(FEATURES, b)},
            "parannus ×1000": float(gain.mean()), f"{100 * (1 - q):.3f} % LV": f"[{lo:.4f}, {hi:.4f}]",
            "parannus tulosta vastaan ×1000 (tiedoksi)": float(gain_y.mean()),
            "tulos": "LÄPI" if lo > 0 else "ei läpi"}


def run(con, out: Path | None = None) -> Path:
    s = settings()["splits"]
    q = FAMILY_ALPHA / N_PAIRS
    tm = load_tm()
    cmap, mapping = map_clubs(con, tm)
    fx = fixtures(con, tm, cmap)
    frames = bt.load_frame(con, s["train"] + s["validation"] + s["test"], leagues=LEAGUES, allow_test=True)
    feats_all = features(frames, fx)
    our_teams = set(frames["home_id"]) | set(frames["away_id"])
    unmapped = sorted(our_teams - set(cmap.values()))
    st1 = pd.DataFrame([evaluate(con, s["train"], s["validation"], feats_all, m, q) for m in COLS])
    passed = st1[st1["tulos"] == "LÄPI"]["markkina"].tolist()
    st2 = pd.DataFrame([evaluate(con, s["train"] + s["validation"], s["test"], feats_all, m, q, allow_test=True)
                        for m in passed])
    n1, n2 = len(passed), int((st2["tulos"] == "LÄPI").sum()) if len(st2) else 0
    eu_share = float((feats_all[["d_prev_europe"]].abs().sum(1) > 0).mean())
    if n2:
        verdict = (f"**Vaihe 1: {n1}/{N_PAIRS} läpäisi. Vaihe 2: {n2} läpäisi.** Korjaus lisätään paperiajoon versiolla "
                   "`paper-a4`, kun cup- ja eurooppapeleille on reaaliaikainen lähde.")
    else:
        verdict = (f"**Vaihe 1: {n1}/{N_PAIRS} läpäisi. Vaihe 2: {n2} läpäisi.** Ennalta kirjatun säännön mukaan "
                   "ottelutiheys on testattu, eikä sitä viritetä enempää. Seuraava kokeilu on A5 (kokoonpanot).")
    f4 = dict(index=False, floatfmt=".4f")
    st2_txt = st2.to_markdown(**f4) if len(st2) else "_Ei ajettu: kumpikaan markkina ei läpäissyt vaihetta 1._"
    desc = feats_all.describe().T[["mean", "std", "min", "max"]]
    out = out or ROOT / "docs" / "experiments" / "model_a4_results.md"
    out.write_text(f"""# Kokeilu A4 – tulokset

Ehdot: [model_a4.md](model_a4.md) (kirjattu ennen ajoa). Commit `{git_commit()}`.
Opetus {s['train']}, validointi {s['validation']}, testi {s['test']} (vain vaiheen 1 läpäisseille).

## Johtopäätös

{verdict}

## 1. Vaihe 1: validointi

Kertoimet sovitettu opetuskausille. Parannus = aikaisen terävän ristientropia sulkeutuvaa vastaan miinus korjatun
(×1000, > 0 = parempi). LV = klusteroitu bootstrap kierroksittain ({N_BOOT} toistoa), Bonferroni {FAMILY_ALPHA} / {N_PAIRS}.

{st1.to_markdown(**f4)}

## 2. Vaihe 2: testi

{st2_txt}

## 3. Data

- Transfermarkt-seuroja yhdistetty: {len(cmap)}. Yhdistämättä jääneet projektin joukkueet ({len(unmapped)}): {", ".join(unmapped) or "–"}.
- Otteluita, joissa kodin ja vieraan edellinen ottelu eroaa eurooppapelin osalta: {100 * eu_share:.1f} %.

Piirteet (kaikki kaudet):

{desc.to_markdown(floatfmt=".3f")}
""", encoding="utf-8")
    mapping.to_csv(out.with_name("model_a4_club_map.csv"), index=False)
    return out
