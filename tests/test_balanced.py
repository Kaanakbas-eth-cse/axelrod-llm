import json

import numpy as np
import pandas as pd
import yaml

from axllm.balanced import (
    balanced_sample,
    fixation_scale,
    fresh_sample,
    model_level,
    primary_tests,
    repeated_behaviours,
    sensitivity,
    single_strategies,
    stratified_test,
    yields,
)
from axllm.config import BalancedConfig
from axllm.summary import _balanced, read_metas

CONFIG = BalancedConfig(
    name="balanced", networks={"name": "x", "graphs": []}, pilot={"small": 10},
    first_index=20, fresh_size=5, group_size=4, sizes=["large", "small"],
)  # fmt: skip
BAR = pd.Series({"score": 2.2, "self_score": 2.8, "invaded": 0.05})


def _table() -> pd.DataFrame:
    rng = np.random.default_rng(1)
    rows = [
        [model, condition, k, 2.0 + rng.random() / 10, 2.5, 0.1 + rng.random() / 10,
         rng.random(), n]
        for n, (model, condition, k) in enumerate(
            (m, c, k) for m in ("large", "small") for c in ("P0", "P3", "P4") for k in range(40)
        )
    ]  # fmt: skip
    return pd.DataFrame(rows, columns=["model", "condition", "index", "score", "self_score",
                                       "invaded", "distance_to_tft", "behaviour_id"])  # fmt: skip


def test_samples_have_equal_sizes_and_skip_the_pilot():
    table = _table()
    fresh, equal = fresh_sample(table, CONFIG), balanced_sample(table, CONFIG)
    assert fresh["index"].min() == 20
    assert (fresh.groupby("model").size() == 5).all()
    assert (equal.groupby(["model", "condition"]).size() == 4).all()
    assert equal.loc[equal["model"] == "small", "index"].min() == 10


def test_primary_tests_count_each_behaviour_once():
    table = _table()
    table.loc[table["index"] >= 20, "behaviour_id"] %= 4
    tests = primary_tests(table, BAR, CONFIG)
    assert len(tests) == 7
    assert tests.loc[0, "n_first"] == 4
    assert tests.loc[2, "share_worse"] == 1


def test_each_model_is_described_alone():
    table = _table()
    levels = model_level(table, BAR, CONFIG)
    assert set(levels) == {"large", "small"}
    part = levels["large"]["invaded"]
    assert part["low"] <= part["median"] <= part["high"]
    assert np.isclose(part["gap"], part["median"] - 0.05)
    single = single_strategies(table, CONFIG)
    assert (single["weaker"], single["stronger"]) == (single["behaviours"], 0)


def test_yields_count_every_answer():
    table = _table()
    table = table[(table["model"] == "large") | (table["index"] % 2 == 0)]
    out = yields(table, BAR)
    assert (out["large"]["usable"], out["small"]["usable"]) == (60, 30)
    assert out["small"]["answers"] == 60
    assert out["small"]["low"] < 0.5 < out["small"]["high"]


def test_fixation_scale_inverts_the_moran_formula():
    r = 1 + fixation_scale(0.1)["advantage"]
    assert np.isclose((1 - 1 / r) / (1 - r**-20), 0.1)


def test_repeated_behaviours_are_grouped_and_compared():
    table = _table().assign(nearest="GTFT", distance=0.1)
    table.loc[table["index"] >= 20, "behaviour_id"] %= 4
    out = repeated_behaviours(table, CONFIG)
    assert (out["programs"], out["distinct"], out["unique"]) == (10, 4, 0)
    assert out["in_several_models"] == 4
    assert out["groups"][0]["invaded_min"] < out["groups"][0]["invaded_max"]


def test_stratified_test_ignores_differences_between_strata():
    # Stratum b is higher and more frequent in x, but nothing differs inside a stratum.
    rng = np.random.default_rng(2)
    x = pd.DataFrame({"s": ["a"] * 5 + ["b"] * 25})
    y = pd.DataFrame({"s": ["a"] * 25 + ["b"] * 5})
    for t in (x, y):
        t["v"] = rng.random(30) + 5 * (t["s"] == "b")
    assert stratified_test(x, y, "v", "s")[1] > 0.05
    shifted = x.assign(v=x["v"] + 2)
    effect, p, strata = stratified_test(shifted, y, "v", "s")
    assert (effect, strata) == (1, 2)
    assert p < 0.001


def _write_meta(root, model, sample, status, recheck=None):
    folder = root / model / "P0" / sample
    folder.mkdir(parents=True)
    meta = {"model": model, "condition": "P0", "sample_id": sample, "status": status,
            "reason": "", "attempts": 1, "corrected": False,
            "attempt_log": [{"reason": ""}]}  # fmt: skip
    if recheck:
        meta["recheck"] = {"status": recheck}
    (folder / "meta.json").write_text(json.dumps(meta), encoding="utf-8")


def test_the_summary_separates_the_second_sample_from_the_new_answers(tmp_path):
    _write_meta(tmp_path / "llm", "small", "s05", "valid")  # pilot
    _write_meta(tmp_path / "llm", "small", "s10", "valid")
    _write_meta(tmp_path / "llm", "small", "s11", "rejected", recheck="valid")
    _write_meta(tmp_path / "llm", "small", "s20", "valid")
    _write_meta(tmp_path / "llm", "small", "s21", "rejected")
    assert len(read_metas(tmp_path / "llm")) == 3
    run = tmp_path / "run"
    run.mkdir()
    config = CONFIG.model_dump(mode="json") | {"llm_root": str(tmp_path / "llm")}
    (run / "config.yaml").write_text(yaml.safe_dump(config), encoding="utf-8")
    table = _table()
    tables = {"tests": primary_tests(table, BAR, CONFIG), "strategies": table,
              "sensitivity": sensitivity(table, BAR, CONFIG),
              "failures": pd.DataFrame(columns=["strategy", "error"])}  # fmt: skip
    names = [f"{m}/{c}/s{k}" for m, c, k in table[["model", "condition", "index"]].to_numpy()]
    tables["strategies"] = table.assign(strategy=names)
    tables["behaviour"] = pd.DataFrame({"strategy": names, "nearest": "GTFT", "distance": 0.1})
    for name, content in tables.items():
        content.to_csv(run / f"{name}.csv", index=False)
    text, data = _balanced(run)
    assert data["rates"]["small"] == {
        "answers": 2, "before": 1, "after": 2, "new_answers": 2, "new_usable": 1,
    }  # fmt: skip
    assert data["group_sizes"] == {"smallest": 4, "largest": 4, "groups": 6}
    assert data["unplanned"]["at_least_gtft"]["strategies"] == 24
    assert data["unplanned"]["at_least_gtft"]["invaded"] == 0  # all mutants succeed too often
    assert set(data["unplanned"]["size_by_condition"]) == {"P0", "P3", "P4"}
    assert data["proximity"]["nearest"] == {"GTFT": 24}
    assert data["repeats"]["programs"] == data["repeats"]["distinct"] == 10
    assert set(data["by_model"]["mutant_p_without"]) == {"large", "small"}
    json.dumps(data["tests"], allow_nan=False)  # the article cannot read NaN
    assert "Planned tests" in text
