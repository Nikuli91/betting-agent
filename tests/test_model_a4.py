import numpy as np
import pandas as pd

from bagent.eval.model_a4 import adjust, fit, team_features


def test_adjust_zero_is_identity_and_direction():
    E = np.array([[0.5, 0.3, 0.2], [0.4, 0.3, 0.3]])
    X = np.array([[1.0], [-1.0]])
    assert np.allclose(adjust(E, X, np.zeros(1), "1x2"), E)
    P = adjust(E, X, np.array([0.5]), "1x2")
    assert P[0, 0] > E[0, 0] and P[1, 0] < E[1, 0]


def test_fit_recovers_coefficient():
    rng = np.random.default_rng(1)
    E = rng.dirichlet([5, 3, 3], 3000)
    X = rng.normal(size=(3000, 1))
    C = adjust(E, X, np.array([0.3]), "1x2")
    assert abs(fit(E, X, C, "1x2")[0] - 0.3) < 1e-3


def test_team_features_uses_only_schedule_and_clips():
    fx = pd.DataFrame({"team": ["t"] * 3, "d": pd.to_datetime(["2024-01-01", "2024-01-04", "2024-01-07"]),
                       "kind": ["europe", "league", "cup"]}).sort_values("d")
    f = team_features(fx, pd.Series(["t"]), pd.Series(pd.to_datetime(["2024-01-04"])))
    assert f.iloc[0].tolist() == [3.0, 1.0, 1.0]  # lepo 3, edellinen Eurooppa, seuraava cup 3 pv päästä
    f = team_features(fx, pd.Series(["t"]), pd.Series(pd.to_datetime(["2024-03-01"])))
    assert f.iloc[0].tolist() == [8.0, 0.0, 0.0]
