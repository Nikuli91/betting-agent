"""Kokeilu A3 (ennalta kirjattu: docs/experiments/model_a3.md, 2026-12-20): heikommat sarjat.

Ajetaan omassa tietokannassa: BAGENT_LEAGUE_SET=experiment.
1. ξ sarjakohtaisesti opetuskausilla (maalimalli, α = 1).
2. Validointi 2023: A2:n mittari ja ehto, Bonferroni 0,025 / 10.
3. Vain läpäisseille: kertaluonteinen testi 2024–2025, w kiinnitetty kausilta 2020–2023.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from bagent.config import ROOT, settings
from bagent.eval import backtest as bt
from bagent.eval import model_a as ma
from bagent.eval import model_a2 as a2
from bagent.eval.phase3 import COLS, market
from bagent.log.forecast_log import git_commit
from bagent.models import pooling as pl
from bagent.models.dixon_coles import DCParams

LEAGUES = ["LEAGUE1", "LEAGUE2", "BUNDESLIGA2", "SERIEB", "SEGUNDA"]
N_PAIRS = 10
FAMILY_ALPHA = 0.025  # A3:n virhebudjetti (puolet A2:sta)
N_BOOT = 2000


def _arrays(con, h, frame: pd.DataFrame, prm: DCParams, mkt: str):
    pa = ma.walk_forward(h, frame, prm)
    e, c = market(con, frame, mkt, "early"), market(con, frame, mkt, "closing")
    cols = COLS[mkt]
    ids = pa.index.intersection(e.index).intersection(c.index)
    f = frame.set_index("match_id").loc[ids]
    groups = (f["season"].astype(int) * 1000 + f["round"].astype(int)).to_numpy()
    return pa.loc[ids, cols].to_numpy(), e.loc[ids, cols].to_numpy(), c.loc[ids, cols].to_numpy(), groups


def _row_ce(p: np.ndarray, t: np.ndarray) -> np.ndarray:
    return -np.sum(t * np.log(np.clip(p, pl.EPS, 1)), axis=-1)


def cluster_lb(x: np.ndarray, groups: np.ndarray, q: float, n_boot: int = N_BOOT, seed: int = 20261220) -> tuple[float, float]:
    """Klusteroitu bootstrap keskiarvolle: (alaraja q/2, yläraja 1 − q/2)."""
    rng = np.random.default_rng(seed)
    ug, inv = np.unique(groups, return_inverse=True)
    sums = np.bincount(inv, weights=x)
    cnts = np.bincount(inv)
    draws = rng.integers(0, len(ug), size=(n_boot, len(ug)))
    means = sums[draws].sum(1) / cnts[draws].sum(1)
    return float(np.quantile(means, q / 2)), float(np.quantile(means, 1 - q / 2))


def stage2(con, h, league: str, mkt: str, prm: DCParams, s: dict, q: float) -> dict:
    fit = bt.load_frame(con, s["train"] + s["validation"], leagues=[league])
    te = bt.load_frame(con, s["test"], leagues=[league], allow_test=True)  # ennalta kirjattu kertaluonteinen testi
    A_f, E_f, C_f, _ = _arrays(con, h, fit, prm, mkt)
    w = pl.fit_w(A_f, E_f, C_f)
    A, E, C, g = _arrays(con, h, te, prm, mkt)
    gain = 1000 * (_row_ce(E, C) - _row_ce(pl.pool(A, E, w), C))
    lo, hi = cluster_lb(gain, g, q)
    return {"sarja": league, "markkina": mkt, "n (testi)": len(A), "w (2020–23)": w,
            "parannus ×1000": float(gain.mean()), f"{100 * (1 - q):.3f} % LV": f"[{lo:.4f}, {hi:.4f}]",
            "tulos": "LÄPI" if lo > 0 else "ei läpi"}


def run(con, out: Path | None = None) -> Path:
    s = settings()["splits"]
    h = ma.load_history(con)
    q = FAMILY_ALPHA / N_PAIRS
    a2.N_BOOT = N_BOOT
    chosen, grids = {}, {}
    for lg in LEAGUES:
        g = a2.tune(con, h, [lg], [1.0], s["train"])
        grids[lg] = g
        chosen[lg] = a2._params(1.0, float(g.iloc[0]["xi"]))
    res, info = [], []
    for lg, prm in chosen.items():
        r, i = a2.evaluate_league(con, h, lg, prm, s, q)
        res += r
        info += i
    res, info = pd.DataFrame(res), pd.DataFrame(info)
    passed = res[res["tulos"] == "LÄPI"]
    st2 = pd.DataFrame([stage2(con, h, r["sarja"], r["markkina"], chosen[r["sarja"]], s, q)
                        for _, r in passed.iterrows()])
    n1, n2 = len(passed), int((st2["tulos"] == "LÄPI").sum()) if len(st2) else 0
    commit = git_commit()
    out = out or ROOT / "docs" / "experiments" / "model_a3_results.md"
    f4 = dict(index=False, floatfmt=".4f")
    params_tab = pd.DataFrame([{"sarja": lg, "ξ": p.xi, "puoliintumisaika vrk": round(np.log(2) / p.xi),
                                "τ_early": p.tau_early} for lg, p in chosen.items()])
    grid_tab = pd.concat([g.assign(sarja=lg) for lg, g in grids.items()])[["sarja", "xi", "n", "ll_1x2", "ll_ou", "ll_sum"]]
    if n2:
        verdict = (f"**Vaihe 1: {n1}/{N_PAIRS} paria läpäisi. Vaihe 2: {n2} paria läpäisi.** Läpäisseet parit "
                   "lisätään paperiajoon versiolla `paper-a3`, kun käyttäjä on päättänyt API-kiintiöstä.")
    else:
        verdict = (f"**Vaihe 1: {n1}/{N_PAIRS} paria läpäisi. Vaihe 2: {n2} paria läpäisi.** Ennalta kirjatun säännön "
                   "mukaan heikommat sarjat on testattu, eikä niitä viritetä enempää. Seuraava kokeilu on A4 (ottelutiheys).")
    st2_txt = st2.to_markdown(**f4) if len(st2) else "_Ei ajettu: yksikään pari ei läpäissyt vaihetta 1._"
    out.write_text(f"""# Kokeilu A3 – tulokset

Ehdot: [model_a3.md](model_a3.md) (kirjattu ennen ajoa). Commit `{commit}`.
Opetus {s['train']}, validointi {s['validation']}, testi {s['test']} (vain vaiheen 1 läpäisseille).

## Johtopäätös

{verdict}

## 1. Vaihe 1: validointi

w mallissa p ∝ p_A^w · p_aikainen_terävä^(1−w), kohde = katteeton terävä sulkeutuva todennäköisyys.
LV = klusteroitu bootstrap kierroksittain ({N_BOOT} toistoa), Bonferroni {FAMILY_ALPHA} / {N_PAIRS}.
Läpäisy: alaraja > {a2.W_TOL} **ja** siirto > 0.

{res.to_markdown(**f4)}

## 2. Vaihe 2: testi

{st2_txt}

## 3. Valitut parametrit (opetuskausilla)

{params_tab.to_markdown(index=False)}

## 4. Tiedoksi: lopputulos kohteena (validointi)

{info.to_markdown(**f4)}

## Liite: ξ-ruudukko

{grid_tab.to_markdown(**f4)}
""", encoding="utf-8")
    return out
