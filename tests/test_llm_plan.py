import numpy as np
import pandas as pd

from axllm.llm_study import compare_levels, confirmatory_tests, is_pilot


def test_pilot_is_read_from_the_sample_index():
    pilot = {"m": 10}
    assert is_pilot("m/P0/s09", pilot)
    assert not is_pilot("m/P0/s10", pilot)
    assert not is_pilot("other/P0/s00", pilot)


def _tables():
    rows, behaviour, duels = [], [], []
    rows.append(["GTFT", "classical", "-", 0.05, 2.2, 0.8, 2.8, 0.9])
    rng = np.random.default_rng(0)
    for model in ("qwen2.5-coder-7b", "qwen2.5-coder-14b"):
        for condition in ("P0", "P3", "P4"):
            for k in range(12):
                sid = f"{model}/{condition}/s{k:02d}"
                rows.append([sid, model, condition, 0.05, 2.0 + rng.random() / 10, 0.5, 2.0, 0.5])
                behaviour.append([sid, model, condition, rng.random()])
                duels.append([sid, model, condition, 0.05, "GTFT", 0.01, 0.1])
    panel = pd.DataFrame(rows, columns=["strategy", "model", "condition", "noise", "score",
                                        "coop", "self_score", "self_coop"])  # fmt: skip
    behaviour = pd.DataFrame(behaviour, columns=["strategy", "model", "condition",
                                                 "distance_to_tft"])  # fmt: skip
    duels = pd.DataFrame(duels, columns=["strategy", "model", "condition", "noise", "opponent",
                                         "invades", "invaded"])  # fmt: skip
    return panel, behaviour, duels


def test_confirmatory_tests_leave_the_pilot_out():
    panel, behaviour, duels = _tables()
    tests = confirmatory_tests(panel, behaviour, duels, {"qwen2.5-coder-7b": 10})
    primary = tests[tests["rank"] == "primary"].set_index("hypothesis")
    # 2 samples of the 7B model and 12 of the 14B model remain in P0.
    assert primary.loc["robustness: tournament, P0 against GTFT", "n_first"] == 14
    assert primary.loc["robustness: tournament, P0 against GTFT", "p_value"] < 0.01
    assert primary.loc["size: 14B against 7B", "n_first"] == 36
    assert primary.loc["size: 14B against 7B", "n_second"] == 6
    assert len(primary) == 7
    assert (tests["p_holm"] >= tests["p_value"]).all()


def test_levels_need_all_three_to_match_gtft():
    panel, behaviour, duels = _tables()
    behaviour["behaviour_id"] = 0
    best = "qwen2.5-coder-7b/P0/s00"
    panel.loc[panel["strategy"] == best, ["score", "self_score"]] = [2.3, 2.9]
    assert compare_levels(panel, behaviour, duels)["0.05"]["at_least_gtft"]["all"] == 0
    duels.loc[duels["strategy"] == best, "invaded"] = 0.02
    result = compare_levels(panel, behaviour, duels)["0.05"]
    assert result["at_least_gtft"] == {"score": 1, "self_score": 1, "invaded": 1, "all": 1}
    assert result["p0_distinct"]["n"] == 1
