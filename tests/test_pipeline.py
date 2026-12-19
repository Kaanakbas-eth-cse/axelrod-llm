"""The whole chain on hand-written answers: generate, validate, play, draw, summarise."""

import json
import time

import pandas as pd
import pytest
import yaml
from typer.testing import CliRunner

from axllm.cli import app


def write(path, data):
    path.write_text(yaml.safe_dump(data), encoding="utf-8")
    return str(path)


@pytest.mark.slow
def test_everything_with_the_mock_provider(tmp_path, monkeypatch):
    monkeypatch.setattr("axllm.payoff_matrix.CACHE", tmp_path / "cache")
    llm, results, figures = tmp_path / "llm", tmp_path / "results", tmp_path / "figures"
    models = {
        "models": [
            {"name": "mock-a", "provider": "mock", "model_id": "mock"},
            {"name": "mock-b", "provider": "mock", "model_id": "mock"},
        ],
        "generation": {"samples_per_condition": 6, "max_retries": 0, "conditions": ["P0", "P4"]},
        "output_root": str(llm),
    }
    shared = {"llm_root": str(llm), "results_root": str(results), "jobs": 1, "turns": 50,
              "classical": ["TitForTat", "GTFT", "WinStayLoseShift", "Grudger", "TitFor2Tats",
                            "ZDGTFT2", "Defector", "Cooperator"]}  # fmt: skip
    configs = {
        "e1": shared | {"name": "e1", "repetitions": 2, "prob_end": 0.05},
        "e2": shared | {"name": "e2", "repetitions": 2, "noise": [0.0, 0.05]},
        "e3": shared | {"name": "e3", "repetitions": 20, "payoff_repetitions": 2, "population": 5},
        "e4": shared | {"name": "e4", "repetitions": 2, "payoff_repetitions": 2, "nodes": 100,
                        "graphs": ["moore", "scale_free"], "betas": [1.0], "generations": 10},
        "llm": shared | {"name": "llm", "repetitions": 2, "noise": [0.0, 0.05],
                         "moran_repetitions": 10, "population": 5, "payoff_repetitions": 2,
                         "networks": {"name": "llm", "repetitions": 1, "nodes": 100, "betas": [1.0],
                                      "graphs": ["moore", "scale_free"], "generations": 5}},
        "balanced": shared | {"name": "balanced", "repetitions": 2, "noise": [0.05],
                              "moran_repetitions": 10, "population": 5, "payoff_repetitions": 2,
                              "networks": {"name": "balanced", "graphs": [], "noise": []},
                              "first_index": 2, "fresh_size": 3, "group_size": 3,
                              "sizes": ["mock-a", "mock-b"]},
    }  # fmt: skip
    runner = CliRunner()

    def call(*args):
        start = time.perf_counter()
        outcome = runner.invoke(app, list(args), catch_exceptions=False)
        assert outcome.exit_code == 0, outcome.output
        print(args[:2], round(time.perf_counter() - start, 1))
        return outcome.output

    path = write(tmp_path / "models.yaml", models)
    assert "12" in call("generate", "--config", path, "--dry-run")
    assert not llm.exists()
    assert "24 generated, 20 valid" in call("generate", "--config", path)
    assert "0 generated" in call("generate", "--config", path)
    assert call("validate", "--root", str(llm)).count("rejected") == 4
    for name, config in configs.items():
        call("run", name, "--config", write(tmp_path / f"{name}.yaml", config))
    call("figures", "--results", str(results), "--output", str(figures))

    run = next((results / "e1").iterdir())
    ranking = pd.read_csv(run / "ranking.csv")
    assert ranking["strategy"].nunique() == 8 + 20
    info = json.loads((run / "run.json").read_text(encoding="utf-8"))
    assert not any(":\\" in p or "file:" in p for p in info["packages"])
    assert {p.stem for p in figures.glob("*.png")} >= {
        "e1_ranking", "e2_noise", "e3_fixation", "e4_shares", "e4_invasions", "e4_snapshots",
        "rejections", "llm_overview",
    }  # fmt: skip
    summary = (results / "SUMMARY.md").read_text(encoding="utf-8")
    assert "memorisation" in summary
    assert "opponent_attribute" in summary and "Kruskal-Wallis" in summary
