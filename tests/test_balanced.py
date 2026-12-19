import numpy as np
import pandas as pd

from axllm.balanced import balanced_sample, fresh_sample, primary_tests, stratified_test
from axllm.config import BalancedConfig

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
