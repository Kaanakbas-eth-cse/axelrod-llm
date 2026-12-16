"""One-off check: 40,000 fresh runs of axelrod on the small-world graph (about 25 minutes).

The default control gave p = 0.02 on this graph. Output kept in results/checks/small_world.txt.
"""

import numpy as np
from joblib import Parallel, delayed
from scipy.stats import binomtest

from axllm.controls import _axelrod_run
from axllm.network import build_graph

EXACT = 0.8661769724366233  # axllm.network.exact_graph_fixation, also in controls.json
if __name__ == "__main__":
    g = build_graph("small_world_0.1", 20, 3)
    edges = [
        (int(u), int(v))
        for u in range(20)
        for v in g.indices[g.indptr[u] : g.indptr[u + 1]]
        if u < v
    ]
    start = (np.arange(20) >= 4).astype(np.int64).tolist()
    w = np.array(
        Parallel(n_jobs=-2, batch_size=50)(
            delayed(_axelrod_run)(edges, start, s) for s in range(10000, 50000)
        )
    )
    print(
        w.mean(),
        binomtest(int(w.sum()), w.size, EXACT),
        [round(x.mean(), 4) for x in np.split(w, 8)],
    )
