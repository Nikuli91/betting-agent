"""Kokeilu A2 (ennalta kirjattu: docs/experiments/model_a2.md, 2026-11-29).

1. Viritys opetuskausilla (walk-forward-log loss 1X2 + yli/alle):
   - xG-sarjat yhdessä: α × ξ, τ_early = 10. α = 1 = vaiheen 3 maalimalli (DC-korjaus ρ mukana).
   - Muut sarjat erikseen: ξ, α = 1.
2. Walk-forward opetus- ja validointikausille valituilla parametreilla.
3. Jokaiselle sarja × markkina -parille: w (kohde = katteeton terävä sulkeutuva p) validoinnissa,
   klusteroitu bootstrap kierroksittain, Bonferroni 1 − 0,05/14. Siirtotesti: opetuskausien w validointiin.
"""
from __future__ import annotations

import itertools
from pathlib import Path

import numpy as np
import pandas as pd

from bagent.config import ROOT, settings
from bagent.eval import backtest as bt
from bagent.eval import model_a as ma
from bagent.eval.phase3 import COLS, _score, market
from bagent.log.forecast_log import git_commit
from bagent.models import pooling as pl
from bagent.models.dixon_coles import DCParams

XG_LEAGUES = ["EPL", "BUNDESLIGA", "LALIGA", "SERIEA", "LIGUE1"]
OTHER_LEAGUES = ["CHAMPIONSHIP", "EREDIVISIE"]
ALPHAS = [1.0, 0.7, 0.5, 0.3, 0.0]
XIS = [0.0005, 0.001, 0.0015, 0.002, 0.003, 0.004]
TAU_EARLY = 10.0
N_PAIRS = 14
FAMILY_ALPHA = 0.05
N_BOOT = 2000
# Toteutusvirheen korjaus (29.11.2026, ensimmäisen ajon jälkeen): pooling.fit_w (bounded, xatol 1e-5) palauttaa
# reunalla noin 6e-6 eikä tasan 0, jolloin "alaraja > 0" täyttyi pyöristysvirheestä. Ehto tarkoittaa aidosti
# positiivista painoa, joten alarajaa verrataan optimoijan tarkkuutta selvästi suurempaan toleranssiin.
W_TOL = 1e-3


def _params(alpha: float, xi: float) -> DCParams:
    if alpha >= 1.0:
        return DCParams(xi=xi, tau_early=TAU_EARLY, variant="goals")
    return DCParams(xi=xi, tau_early=TAU_EARLY, variant="blend", alpha=alpha)


def tune(con, h: ma.History, leagues: list[str], alphas: list[float], seasons: list[int]) -> pd.DataFrame:
    frames = {lg: bt.load_frame(con, seasons, leagues=[lg]) for lg in leagues}
    rows = []
    for a, xi in itertools.product(alphas, XIS):
        prm = _params(a, xi)
        tot = {"ll_1x2": 0.0, "ll_ou": 0.0, "n": 0}
        for lg, f in frames.items():
            s = _score(ma.walk_forward(h, f, prm), f)
            for k in ("ll_1x2", "ll_ou"):
                tot[k] += s[k] * s["n"]
            tot["n"] += s["n"]
        rows.append({"alpha": a, "xi": xi, "n": tot["n"], "ll_1x2": tot["ll_1x2"] / tot["n"],
                     "ll_ou": tot["ll_ou"] / tot["n"]})
    df = pd.DataFrame(rows)
    df["ll_sum"] = df["ll_1x2"] + df["ll_ou"]
    return df.sort_values("ll_sum").reset_index(drop=True)


def evaluate_league(con, h, league: str, prm: DCParams, s: dict, q: float) -> tuple[list[dict], list[dict]]:
    tr = bt.load_frame(con, s["train"], leagues=[league])
    va = bt.load_frame(con, s["validation"], leagues=[league])
    pa = {"tr": ma.walk_forward(h, tr, prm), "va": ma.walk_forward(h, va, prm)}
    fr = {"tr": tr, "va": va}
    early = {k: {m: market(con, fr[k], m, "early") for m in COLS} for k in fr}
    close = {k: {m: market(con, fr[k], m, "closing") for m in COLS} for k in fr}
    res, info = [], []
    for mkt, cols in COLS.items():
        def arrays(k):
            ids = pa[k].index.intersection(early[k][mkt].index).intersection(close[k][mkt].index)
            f = fr[k].set_index("match_id").loc[ids]
            return (pa[k].loc[ids, cols].to_numpy(), early[k][mkt].loc[ids, cols].to_numpy(),
                    close[k][mkt].loc[ids, cols].to_numpy(), pl.one_hot(f[f"y_{mkt}"].to_numpy(), len(cols)),
                    f["round"].to_numpy())
        A_tr, E_tr, C_tr, _, _ = arrays("tr")
        A, E, C, Y, groups = arrays("va")
        w = pl.fit_w(A, E, C)
        _, _, ws = pl.bootstrap_w(A, E, C, n_boot=N_BOOT, groups=groups)
        lo, hi = float(np.quantile(ws, q / 2)), float(np.quantile(ws, 1 - q / 2))
        w_tr = pl.fit_w(A_tr, E_tr, C_tr)
        transfer = 1000 * (pl.cross_entropy(E, C) - pl.cross_entropy(pl.pool(A, E, w_tr), C))
        passed = lo > W_TOL and transfer > 0
        res.append({"sarja": league, "markkina": mkt, "n (validointi)": len(A), "w": w,
                    f"{100 * (1 - q):.2f} % LV": f"[{lo:.6f}, {hi:.3f}]", "w (opetus)": w_tr,
                    "siirto ×1000": transfer, "tulos": "LÄPI" if passed else "ei läpi"})
        # Tiedoksi: lopputulos kohteena ja log loss
        w1 = pl.fit_w(A, E, Y)
        info.append({"sarja": league, "markkina": mkt, "log loss A2": pl.cross_entropy(A, Y),
                     "log loss aikainen terävä": pl.cross_entropy(E, Y), "w (kohde tulos)": w1,
                     "parannus ×1000 (in-sample)": 1000 * (pl.cross_entropy(E, Y) - pl.cross_entropy(pl.pool(A, E, w1), Y))})
    return res, info


def run(con, out: Path | None = None) -> Path:
    s = settings()["splits"]
    h = ma.load_history(con)
    q = FAMILY_ALPHA / N_PAIRS
    grid_xg = tune(con, h, XG_LEAGUES, ALPHAS, s["train"])
    best = grid_xg.iloc[0]
    chosen = {lg: _params(float(best["alpha"]), float(best["xi"])) for lg in XG_LEAGUES}
    grids_other = {}
    for lg in OTHER_LEAGUES:
        g = tune(con, h, [lg], [1.0], s["train"])
        grids_other[lg] = g
        chosen[lg] = _params(1.0, float(g.iloc[0]["xi"]))
    res, info = [], []
    for lg, prm in chosen.items():
        r, i = evaluate_league(con, h, lg, prm, s, q)
        res += r
        info += i
    res, info = pd.DataFrame(res), pd.DataFrame(info)
    n_pass = int((res["tulos"] == "LÄPI").sum())
    commit = git_commit()
    out = out or ROOT / "docs" / "experiments" / "model_a2_results.md"
    f4 = dict(index=False, floatfmt=".4f")
    params_tab = pd.DataFrame([{"sarja": lg, "α": p.alpha if p.variant == "blend" else 1.0, "ξ": p.xi,
                                "puoliintumisaika vrk": round(np.log(2) / p.xi), "τ_early": p.tau_early}
                               for lg, p in chosen.items()])
    verdict = (f"**{n_pass}/{N_PAIRS} paria läpäisi.** " +
               ("Ennalta kirjatun säännön mukaan kokeilu lopetetaan, eikä tilastomallia viritetä enempää."
                if n_pass == 0 else
                "Läpäisseet parit lisätään paperiajoon omalla versiotunnisteella (ei vaikuta paperikauden porttiin)."))
    out.write_text(f"""# Kokeilu A2 – tulokset

Ehdot: [model_a2.md](model_a2.md) (kirjattu ennen ajoa). Commit `{commit}`.
Opetus {s['train']}, validointi {s['validation']}. Testikaudet eivät ole mukana.

## Johtopäätös

{verdict}

## 1. Läpäisy (ensisijainen mittari)

w mallissa p ∝ p_A2^w · p_aikainen_terävä^(1−w), kohde = katteeton terävä sulkeutuva todennäköisyys.
LV = klusteroitu bootstrap kierroksittain ({N_BOOT} toistoa), Bonferroni {N_PAIRS} paria.
Siirto = opetuskausilla sovitetun w:n parannus validointikauden ristientropiaan (×1000, > 0 = parempi).
Läpäisy vaatii: LV:n alaraja > 0 **ja** siirto > 0.

**Toteutusvirheen korjaus:** ensimmäisessä ajossa (commit `25f80f1`) kolme paria "läpäisi", koska painon
optimoija palauttaa nollan sijaan noin 0,000006 ja alaraja oli siksi muodollisesti > 0. Ehto tarkoittaa aidosti
positiivista painoa, joten alarajaa verrataan nyt toleranssiin {W_TOL} (optimoijan tarkkuus 0,00001). Ehtoa
itsessään ei muutettu. Alaraja näytetään kuudella desimaalilla.

{res.to_markdown(**f4)}

## 2. Valitut parametrit (opetuskausilla)

{params_tab.to_markdown(index=False)}

xG-sarjojen yhteinen viritys (10 parasta; α = 1 on vaiheen 3 maalimalli):

{grid_xg.head(10).to_markdown(**f4)}

## 3. Tiedoksi: lopputulos kohteena (validointi)

w > 0 tässä voi johtua myös markkinan lievästä ylivarmuudesta eikä mallin omasta informaatiosta, joten tämä ei ole
läpäisyehto.

{info.to_markdown(**f4)}
""", encoding="utf-8")
    grid_xg.to_csv(out.with_name("model_a2_grid_xg.csv"), index=False)
    return out
