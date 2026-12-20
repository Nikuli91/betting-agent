import numpy as np

from bagent.eval.model_a3 import cluster_lb


def test_cluster_lb_brackets_mean_and_widens_with_clusters():
    rng = np.random.default_rng(0)
    g = np.repeat(np.arange(50), 10)
    x = rng.normal(0.5, 1, 50)[g] + rng.normal(0, 0.1, 500)  # vahva klusterikorrelaatio
    lo, hi = cluster_lb(x, g, 0.05)
    assert lo < x.mean() < hi
    lo_i, hi_i = cluster_lb(x, np.arange(500), 0.05)
    assert (hi - lo) > 2 * (hi_i - lo_i)  # klusterointi ei saa kaventaa väliä
