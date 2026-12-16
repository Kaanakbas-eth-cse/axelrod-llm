"""Behaviour of a strategy, measured by playing it. The code itself is never read."""

import numpy as np
import pandas as pd
from axelrod.action import Action
from joblib import Parallel, delayed

from axllm.engine import play_actions, summarise
from axllm.registry import CLASSICAL, Spec
from axllm.seeds import derive_seed

PROBES = [("Cooperator", 1), ("Defector", 1), ("Alternator", 1), ("TitForTat", 1),
          ("Random", 1), ("Random", 2), ("Random", 3)]  # fmt: skip
TURNS = 200


def probe_vector(spec: Spec) -> np.ndarray:
    """Moves against every probe, as one vector of 0 and 1 (1 is cooperation)."""
    moves = []
    for probe, k in PROBES:
        actions = play_actions(spec, Spec(probe), derive_seed("probe", probe, k), TURNS)
        moves += [mine is Action.C for mine, _ in actions]
    return np.array(moves)


def hamming(x: np.ndarray, y: np.ndarray) -> float:
    return float((x != y).mean())


def properties(spec: Spec) -> dict[str, bool | float]:
    """Axelrod's properties, read from matches against the reference set without noise.

    nice: never the first to defect.
    provocable: answers an isolated defection of a cooperative partner within three turns.
    forgiving: cooperates again within ten turns after such an answer.
    envy: share of reference opponents it outscores.
    """
    nice, outscored = True, 0
    for name in CLASSICAL:
        actions = play_actions(spec, Spec(name), derive_seed("properties", name), TURNS)
        mine = [a is Action.D for a, _ in actions]
        theirs = [b is Action.D for _, b in actions]
        first_mine = mine.index(True) if True in mine else TURNS
        first_theirs = theirs.index(True) if True in theirs else TURNS
        nice &= first_mine >= TURNS or first_mine > first_theirs
        result = summarise(actions)
        outscored += result.score_a > result.score_b
    provoked, forgave = _single_defection(spec)
    return {
        "nice": nice,
        "provocable": provoked,
        "forgiving": forgave,
        "envy": outscored / len(CLASSICAL),
    }


def _single_defection(spec: Spec, when: int = 20) -> tuple[bool, bool]:
    """Play against a partner that cooperates, except on one turn."""
    import axelrod as axl

    from axllm.registry import make_player

    player = make_player(spec, 1)
    player.set_seed(1)
    partner = axl.MockPlayer([Action.C] * when + [Action.D] + [Action.C] * 40)
    moves = []
    for turn in range(when + 30):
        move, reply = player.strategy(partner), partner.strategy(player)
        player.update_history(move, reply)
        partner.update_history(reply, move)
        moves.append((turn, move))
    after = [m for t, m in moves if t > when]
    if Action.D not in after[:3] or all(m is Action.D for t, m in moves if t <= when):
        return False, all(m is Action.C for m in after[-5:])
    return True, Action.C in after[after.index(Action.D) : after.index(Action.D) + 11]


def classify(specs: list[Spec], jobs: int = -2) -> pd.DataFrame:
    """Nearest classical strategy for each spec, itself excluded, and its properties."""
    references = [Spec(name) for name in CLASSICAL]
    extra = [s for s in specs if s not in references]
    vectors = Parallel(n_jobs=jobs)(delayed(probe_vector)(s) for s in references + extra)
    vectors = dict(zip([s.id for s in references + extra], vectors, strict=True))
    traits = Parallel(n_jobs=jobs)(delayed(properties)(s) for s in specs)
    rows = []
    for spec, trait in zip(specs, traits, strict=True):
        distances = {
            r.id: hamming(vectors[spec.id], vectors[r.id]) for r in references if r.id != spec.id
        }
        nearest = min(distances, key=distances.get)
        rows.append(
            {
                "strategy": spec.id,
                "model": spec.model,
                "condition": spec.condition,
                "nearest": nearest,
                "distance": distances[nearest],
                "distance_to_tft": distances.get("TitForTat", 0.0),
                **trait,
            }
        )
    return pd.DataFrame(rows)


def ashlock(spec: Spec, jobs: int = 1, step: float = 0.25) -> pd.DataFrame:
    """Ashlock fingerprint: mean score against joss-ann versions of Tit for Tat."""
    import axelrod as axl

    from axllm.registry import make_player

    fingerprint = axl.AshlockFingerprint(make_player(spec, 1), axl.TitForTat)
    scores = fingerprint.fingerprint(
        turns=50, repetitions=5, step=step, processes=jobs, progress_bar=False, seed=1
    )
    return pd.DataFrame([{"x": p.x, "y": p.y, "score": s} for p, s in scores.items()])
