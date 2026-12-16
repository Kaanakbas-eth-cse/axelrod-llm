import json
from collections import Counter

import pytest

from axllm.config import ModelConfig, ModelsFile, load
from axllm.engine import play_actions, play_repeated
from axllm.extract import ExtractionError, extract_code
from axllm.generate import build_prompt, estimate, generate_all, generate_one, pending_jobs
from axllm.providers import Provider
from axllm.providers.mock import STRATEGIES
from axllm.registry import Spec, llm_specs


def mock_config(tmp_path, **generation):
    defaults = {"samples_per_condition": 6, "max_retries": 0, "conditions": ["P0"]}
    return ModelsFile.model_validate(
        {
            "models": [{"name": "mock", "provider": "mock", "model_id": "mock"}],
            "generation": defaults | generation,
            "output_root": str(tmp_path / "llm"),
        }
    )


def test_extraction():
    assert extract_code("a\n```python\nx = 1\n```\n") == "x = 1\n"
    for text in ("no code", "```\na\n```\n```\nb\n```"):
        with pytest.raises(ExtractionError):
            extract_code(text)


def test_prompts_change_one_variable():
    base = build_prompt("P0", 0.05)
    for condition in ("P1", "P2", "P3"):
        changed = set(build_prompt(condition, 0.05).splitlines()) ^ set(base.splitlines())
        assert len([line for line in changed if line.strip()]) == 1
    assert "0,05" in build_prompt("P3", 0.05)
    assert "self._random" in base


def test_disguised_prompt_hides_the_game():
    prompt = build_prompt("P4", 0.05).lower()
    for word in ("prisonnier", "coop", "trahi", "axelrod"):
        assert word not in prompt


def test_mock_pipeline_rejects_the_two_defective_strategies(tmp_path):
    config = mock_config(tmp_path)
    metas = generate_all(config)
    assert Counter(m["status"] for m in metas) == {"valid": 4, "rejected": 2}
    assert metas[4]["reason"] == "opponent_attribute"
    assert metas[5]["reason"] == "reset_failure"  # shared counter, caught by the replay
    assert len(llm_specs(config.output_root)) == 4
    assert pending_jobs(config) == []  # everything is cached


def test_generated_tit_for_tat_matches_the_library(tmp_path):
    config = mock_config(tmp_path, samples_per_condition=1)
    generate_all(config)
    mine = llm_specs(config.output_root)[0]
    for noise in (0.0, 0.1):
        ours = play_actions(mine, Spec("Prober"), 3, 200, noise)
        assert ours == play_actions(Spec("TitForTat"), Spec("Prober"), 3, 200, noise)


def test_retry_is_marked(tmp_path):
    class Scripted(Provider):
        usage = {}
        answers = [STRATEGIES["cheater"], STRATEGIES["grim"]]

        def complete(self, system, user, temperature, seed):
            return f"```python\n{self.answers.pop(0)}```"

    config = mock_config(tmp_path, max_retries=2)
    meta = generate_one(pending_jobs(config)[0], Scripted(), config)
    assert (meta["status"], meta["attempts"], meta["corrected"]) == ("valid", 2, True)
    folder = tmp_path / "llm/mock/P0/s00"
    assert "opponent.strategy" in (folder / "raw_response_attempt1.txt").read_text("utf-8")
    assert json.loads((folder / "meta.json").read_text("utf-8"))["sha256"]


def test_estimate_and_placeholder(tmp_path):
    config = mock_config(tmp_path, max_retries=2)
    config.models = [
        ModelConfig(
            name="m",
            provider="anthropic",
            model_id="<model id>",
            usd_per_mtok_input=1,
            usd_per_mtok_output=10,
        )
    ]
    row = estimate(config)[0]
    assert (row["calls"], row["max_calls"]) == (6, 18)
    assert row["max_usd"] == pytest.approx(3 * row["usd"])
    with pytest.raises(ValueError, match="model_id"):
        generate_all(config)


def test_module_random_is_reproducible(tmp_path):
    source = (
        "import axelrod\nimport random\n\n\nclass LLMStrategy(axelrod.Player):\n"
        "    def strategy(self, opponent):\n"
        "        return random.choice([axelrod.Action.C, axelrod.Action.D])\n"
    )
    (tmp_path / "strategy.py").write_text(source, encoding="utf-8")
    spec = Spec("x/P0/s00", str(tmp_path), "x", "P0")
    runs = [play_repeated(spec, Spec("TitForTat"), range(3), "t") for _ in range(2)]
    assert runs[0] == runs[1]
    assert runs[0][0] != runs[0][1]


def test_shipped_configs_load():
    for path in ("configs/models.yaml", "configs/models.mock.yaml"):
        load(path, ModelsFile)
