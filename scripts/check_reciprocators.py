"""Exploratory check, added after review: why does Grudger win mixed populations on sparse
networks under noise? Each pair of reciprocal strategies is run as an invasion (25 clustered
invaders), at 5% noise with the Fermi rule (beta = 10), on the torus with 8 neighbours, the
small world (p = 0.1) and the complete graph. Same settings as E4. Output kept in
results/checks/reciprocators.txt.
"""

from itertools import permutations

import pandas as pd
from joblib import Parallel, delayed

from axllm.config import NetworkConfig
from axllm.network import _condition
from axllm.payoff_matrix import compute_payoffs
from axllm.registry import classical_specs

STRATEGIES = ["TitForTat", "GTFT", "WinStayLoseShift", "Grudger", "Defector", "Cooperator"]
RECIPROCAL = ["TitForTat", "GTFT", "WinStayLoseShift", "Grudger"]
GRAPHS = ["moore", "small_world_0.1", "complete"]

if __name__ == "__main__":
    config = NetworkConfig(
        name="check_reciprocators", graphs=GRAPHS, betas=[10.0], repetitions=100
    )
    specs = classical_specs(STRATEGIES)
    payoffs = compute_payoffs(specs, 0.05, config.turns, config.payoff_repetitions, jobs=2)
    names = [s.id for s in specs]
    pairs = [(names.index(a), names.index(b)) for a, b in permutations(RECIPROCAL, 2)]
    results = Parallel(n_jobs=2)(
        delayed(_condition)(config, names, payoffs.mean, payoffs.coop, 0.05, g, 10.0, True, p)
        for g in GRAPHS
        for p in pairs
    )
    runs = pd.DataFrame([row for rows, _ in results for row in rows])
    final = runs[runs["strategy"] == runs["invader"]]
    shares = final.groupby(["graph", "invader", "resident"])["share"].mean().unstack()
    matrix = pd.DataFrame(payoffs.mean, index=names, columns=names)
    pd.set_option("display.width", 200)
    print("Mean payoff per round, row against column, 5% noise:\n")
    print(matrix.round(2).to_string())
    print("\nFinal share of 25 invaders (rows) among 875 residents (columns), 100 runs:\n")
    for graph, table in shares.groupby(level=0):
        print(graph)
        print(table.droplevel(0).round(2).to_string(), "\n")
