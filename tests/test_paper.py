"""Paperiajo: pörssin palkkio ja ottelukohtaiset syötteet."""
import numpy as np
import pandas as pd
import pytest

from bagent.agent import run as agent


def test_effective_odds_commission():
    assert agent.effective_odds(3.0, "betfair_ex_eu") == pytest.approx(1 + 2 * 0.95)
    assert agent.effective_odds(3.0, "coolbet") == 3.0


def test_match_inputs_best_user_price_and_sharp():
    rows = []
    for book, pr in (("pinnacle", (2.0, 3.6, 4.0)), ("coolbet", (2.1, 3.4, 3.9)),
                     ("betfair_ex_eu", (2.2, 3.7, 4.2)), ("williamhill", (1.9, 3.3, 4.5))):
        for s, p in zip("HDA", pr):
            rows.append(dict(bookmaker=book, market="h2h", selection=s, price=p))
    g = pd.DataFrame(rows)
    inp = agent.match_inputs(g, "1x2", np.array([0.45, 0.28, 0.27]))
    assert inp["sharp_book"] == "pinnacle"
    assert inp["p_sharp"].sum() == pytest.approx(1)
    # H: betfair 2.2 -> 1 + 1.2·0.95 = 2.14 > coolbet 2.1; A: williamhill ei ole käyttäjän välittäjä
    assert inp["user"]["H"] == (pytest.approx(2.14), "betfair_ex_eu")
    assert inp["user"]["A"][1] == "betfair_ex_eu"
    assert inp["X"].shape == (3, 4) and np.all(inp["X"][:, 2] == 0)


def _sig(n, clv, strategy="markkina", market="1x2", version="paper-v1", created="2026-12-01"):
    rng = np.random.default_rng(0)
    return pd.DataFrame({"strategy": strategy, "market": market, "model_version": version,
                         "created_at": pd.Timestamp(created, tz="UTC"),
                         "clv": clv + rng.normal(0, 0.01, n), "day": [f"d{i % 40}" for i in range(n)]})


def test_gate_passes_only_with_enough_signals_and_positive_lower_bound():
    from bagent.eval.paper import gate_table
    t, _ = gate_table(_sig(310, 0.02), today="2027-01-30")
    row = t[(t.strategia == "markkina") & (t.markkina == "1x2")].iloc[0]
    assert row["tila"] == "LÄPI" and row["n"] == 310
    t, _ = gate_table(_sig(200, 0.02), today="2027-01-30")
    assert t.iloc[0]["tila"] == "n kesken"
    t, _ = gate_table(_sig(310, -0.01), today="2027-01-30")
    assert t.iloc[0]["tila"] == "ei läpi"


def test_gate_ignores_other_versions_and_late_signals():
    from bagent.eval.paper import gate_table
    df = pd.concat([_sig(310, 0.02, version="paper-v2"), _sig(310, 0.02, created="2027-02-05")])
    t, head = gate_table(df, today="2026-12-15")
    assert t.iloc[0]["n"] == 0 and "Väliaikainen" in head
