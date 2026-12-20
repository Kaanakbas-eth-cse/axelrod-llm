import numpy as np

from axllm.config import LongConfig, NetworkConfig, ProbesConfig
from axllm.followup import extended_vector, label, probe_list, run_long
from axllm.registry import Spec

PROBES = ProbesConfig(
    name="p", max_index=150, rechecked=True, first=20, quiet=1, noisy=1, noise_level=0.05
)


def test_new_probes_separate_strategies_that_agree_without_noise():
    # Both always cooperate with each other until an error: only noise can tell them apart.
    quiet = [("Cooperator", 0.0, 10)]
    noisy = [("Cooperator", 0.05, 10)]
    tft, grudger = Spec("TitForTat"), Spec("Grudger")
    assert (extended_vector(tft, quiet) == extended_vector(grudger, quiet)).all()
    assert (extended_vector(tft, noisy) != extended_vector(grudger, noisy)).any()


def test_probe_vectors_are_reproducible_and_labelled():
    probes = probe_list(PROBES)
    assert len(probes) == 28
    a, b = (extended_vector(Spec("TitForTat"), probes[-3:]) for _ in range(2))
    c = extended_vector(Spec("Defector"), probes[-3:])
    assert a.shape == (3, 200)
    assert np.array_equal(label([a, b, c]), [0, 0, 1])


def test_long_runs_report_every_checkpoint():
    net = NetworkConfig(
        name="long", classical=["TitForTat", "Defector"], nodes=25, graphs=["complete"],
        betas=[10.0], imitation=False, noise=[0.0], repetitions=3, generations=40, invaders=4,
        payoff_repetitions=2,
    )  # fmt: skip
    config = LongConfig(
        name="long", max_index=20, rechecked=False, pilot={}, checkpoints=[10, 40],
        networks=net, generated=net, jobs=1,
    )  # fmt: skip
    table = run_long(config)["classical"]
    assert set(table["scenario"]) == {"mix", "invasion"}
    totals = table.groupby(["scenario", "invader"])[["share_10", "share_40"]].sum()
    assert np.allclose(totals, 1)
    assert (table["settled_10"] <= table["settled_40"]).all()
