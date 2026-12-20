"""Two checks asked for by a review, after every result was known. Exploratory.

``probes``: programs were grouped by their moves in seven matches without noise. Do the groups
hold in matches they were not built from, and does the count change the results?
``long``: networks were stopped after 500 generations. What changes after ten times more?
"""

from itertools import combinations, product

import numpy as np
import pandas as pd
from axelrod.action import Action
from joblib import Parallel, delayed

from axllm.classify import TURNS, probe_vector
from axllm.config import LongConfig, ProbesConfig
from axllm.engine import play_actions
from axllm.network import _condition
from axllm.payoff_matrix import compute_payoffs
from axllm.registry import CLASSICAL, Spec, classical_specs, llm_specs
from axllm.seeds import derive_seed


def probe_list(config: ProbesConfig) -> list[tuple[str, float, int]]:
    """New matches (opponent, noise, number): none of them was used to define behaviours."""
    quiet = [(name, 0.0, 10 + k) for name in CLASSICAL for k in range(config.quiet)]
    noisy = [(name, config.noise_level, 10 + k) for name in CLASSICAL for k in range(config.noisy)]
    return quiet + noisy


def extended_vector(spec: Spec, probes: list[tuple[str, float, int]]) -> np.ndarray:
    """One row of moves per match, as carried out. Errors fall on the same turns for everyone."""
    rows = []
    for opponent, noise, k in probes:
        seed = derive_seed("more probes", opponent, noise, k)
        actions = play_actions(spec, Spec(opponent), seed, TURNS, noise)
        rows.append([mine is Action.C for mine, _ in actions])
    return np.array(rows)


def _vectors(spec: Spec, probes: list[tuple[str, float, int]]) -> tuple:
    """Moves against the old and the new probes, or the error of a program that crashes."""
    try:
        return probe_vector(spec), extended_vector(spec, probes), ""
    except Exception as error:  # generated code may raise anything
        return None, None, f"{type(error).__name__}: {error}"


def label(vectors: list[np.ndarray]) -> np.ndarray:
    return pd.factorize(pd.Series([v.tobytes() for v in vectors]))[0]


def run_probes(config: ProbesConfig) -> dict[str, pd.DataFrame]:
    """Regroup the programs with more probes, and compare pairs that shared a behaviour."""
    specs = llm_specs(config.llm_root, config.max_index, config.rechecked)
    probes = probe_list(config)
    played = Parallel(n_jobs=config.jobs)(delayed(_vectors)(s, probes) for s in specs)
    crashes = [(s.id, error) for s, (_, _, error) in zip(specs, played, strict=True) if error]
    specs = [s for s, (_, _, error) in zip(specs, played, strict=True) if not error]
    first, more = zip(*[(a, b) for a, b, error in played if not error], strict=True)
    quiet = np.array([noise == 0 for _, noise, _ in probes])
    groups = pd.DataFrame({
        "strategy": [s.id for s in specs],
        "original": label(first),
        "quiet": label([np.r_[a, b[quiet].ravel()] for a, b in zip(first, more, strict=True)]),
        "all": label([np.r_[a, b.ravel()] for a, b in zip(first, more, strict=True)]),
    })  # fmt: skip
    chosen = np.flatnonzero(
        groups["strategy"].str.contains("/P0/")
        & (groups["strategy"].str.extract(r"/s(\d+)$", expand=False).astype(int) >= config.first)
    )
    rows = []
    for a, b in combinations(chosen, 2):
        if groups["original"][a] == groups["original"][b]:
            differ = more[a] != more[b]
            for kind, part in ((0.0, differ[quiet]), (config.noise_level, differ[~quiet])):
                rows.append([groups["original"][a], specs[a].id, specs[b].id, kind, len(part),
                             int(part.any(axis=1).sum()), part.mean()])  # fmt: skip
    columns = ["original", "first", "second", "noise", "matches", "different", "share_of_moves"]
    return {
        "groups": groups,
        "pairs": pd.DataFrame(rows, columns=columns),
        "crashes": pd.DataFrame(crashes, columns=["strategy", "error"]),
    }


def _follow(net, names, payoffs, noise, graph, rule, scenario, checkpoints) -> list[dict]:
    runs, series = _condition(
        net, names, payoffs.mean, payoffs.coop, noise, graph, rule, True, scenario
    )
    runs = pd.DataFrame(runs)
    stop = runs.drop_duplicates("repetition")["generations"]
    keys = ["noise", "graph", "rule", "scenario", "invader", "resident"]
    origin = runs.iloc[0][keys].to_dict()
    rows = []
    for name, part in series.groupby("strategy"):
        part = part.set_index("generation")
        row = origin | {"strategy": name}
        for g in checkpoints:
            row[f"share_{g}"] = part["share"][g]
            row[f"cooperation_{g}"] = part["cooperation"][g]
            # A run that stops has a single strategy left, or no node wants to change.
            row[f"settled_{g}"] = float((stop < g).mean())
        rows.append(row)
    return rows


def run_long(config: LongConfig) -> dict[str, pd.DataFrame]:
    """The conditions of e4 with mean payoffs, then P0 programs against Defector, for longer."""
    net = config.networks
    specs = classical_specs(net.classical)
    names = [s.id for s in specs]
    defector = names.index("Defector")
    others = [i for i in range(len(names)) if i != defector]
    scenarios = [None, *[(i, defector) for i in others], *[(defector, i) for i in others]]
    rules = ([None] if net.imitation else []) + net.betas
    payoffs = {
        e: compute_payoffs(specs, e, net.turns, net.payoff_repetitions, config.jobs)
        for e in net.noise
    }
    jobs = Parallel(n_jobs=config.jobs)
    classical = jobs(
        delayed(_follow)(net, names, payoffs[e], e, g, r, s, config.checkpoints)
        for e, g, r, s in product(net.noise, net.graphs, rules, scenarios)
    )
    generated = config.generated
    programs = [
        s
        for s in llm_specs(config.llm_root, config.max_index, config.rechecked)
        if s.condition == "P0" and int(s.id.rsplit("/s", 1)[1]) >= config.pilot.get(s.model, 0)
    ]

    def one(spec: Spec) -> list[dict]:
        pair = [spec, Spec("Defector")]
        rows = []
        for e in generated.noise:
            values = compute_payoffs(pair, e, net.turns, net.payoff_repetitions, jobs=1)
            for g, beta in product(generated.graphs, generated.betas):
                rows += _follow(
                    generated, [s.id for s in pair], values, e, g, beta, (0, 1), config.checkpoints
                )
        return [r | {"model": spec.model} for r in rows if r["strategy"] == spec.id]

    followed = jobs(delayed(one)(s) for s in programs)
    return {
        "classical": pd.DataFrame([r for rows in classical for r in rows]),
        "generated": pd.DataFrame([r for rows in followed for r in rows]),
    }
