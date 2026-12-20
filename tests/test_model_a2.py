"""Malli A2: maalien ja xG:n yhdistelmäkohde (docs/experiments/model_a2.md)."""
import pandas as pd

from bagent.eval import model_a as ma
from bagent.models.dixon_coles import DCParams
from tests.conftest import utc


def _hist():
    res = pd.DataFrame(dict(match_id=["a", "b"], league="EPL", season=2023,
                            kickoff_utc=[utc(2023, 8, 12, 14), utc(2023, 8, 19, 14)], home_id=["x", "y"],
                            away_id=["y", "x"], home_goals=[2, 0], away_goals=[0, 1],
                            available_at=[utc(2023, 8, 12, 17), utc(2023, 8, 19, 17)]))
    xg = pd.DataFrame(dict(match_id=["a", "b"], home_xg=[1.0, 0.4], away_xg=[0.6, 1.4],
                           available_at=[utc(2023, 8, 13, 14), utc(2023, 8, 20, 14)]))
    return ma.History(res, xg, pd.DataFrame(columns=["league", "kickoff_utc", "team_id", "elo", "available_at"]))


def test_blend_target_is_weighted_mix():
    t = ma.training_set(_hist(), "EPL", utc(2023, 9, 1), DCParams(variant="blend", alpha=0.25))
    a = t.set_index("match_id")
    assert a.loc["a", "y_home"] == 0.25 * 2 + 0.75 * 1.0
    assert a.loc["b", "y_away"] == 0.25 * 1 + 0.75 * 1.4


def test_blend_respects_xg_availability():
    # b:n tulos on saatavilla, mutta xG vasta myöhemmin -> b putoaa pois blend-opetusjoukosta
    t = ma.training_set(_hist(), "EPL", utc(2023, 8, 20, 0), DCParams(variant="blend", alpha=0.5))
    assert list(t["match_id"]) == ["a"]


def test_fit_w_boundary_is_below_tolerance():
    """Kun oikea paino on 0, optimoija palauttaa ~1e-5 – läpäisyehdon toleranssin pitää olla tätä suurempi."""
    import numpy as np

    from bagent.eval.model_a2 import W_TOL
    from bagent.models import pooling as pl
    rng = np.random.default_rng(0)
    e = rng.dirichlet([5, 3, 3], 400)
    a = rng.dirichlet([5, 3, 3], 400)
    w = pl.fit_w(a, e, e)
    assert 0 <= w < W_TOL
