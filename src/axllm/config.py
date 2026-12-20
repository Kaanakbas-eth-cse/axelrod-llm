"""Typed configuration files. Unknown keys are errors, so typos do not pass silently."""

from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field

Condition = Literal["P0", "P1", "P2", "P3", "P4"]
CLASSICAL_SUBSET = [
    "TitForTat", "GTFT", "WinStayLoseShift", "Grudger", "Defector", "Cooperator",
]  # fmt: skip


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", protected_namespaces=())


class ModelConfig(Strict):
    name: str = Field(pattern=r"^[A-Za-z0-9._-]+$")
    provider: Literal["anthropic", "openai", "mock"]
    model_id: str
    send_temperature: bool = False
    effort: str | None = None
    base_url: str | None = None
    api_key_env: str = "OPENAI_API_KEY"
    usd_per_mtok_input: float | None = None
    usd_per_mtok_output: float | None = None
    samples_per_condition: int | None = None  # overrides the value in generation


class GenerationConfig(Strict):
    temperature: float = 1.0
    samples_per_condition: int = 10
    max_retries: int = 2
    conditions: list[Condition] = ["P0", "P1", "P2", "P3", "P4"]
    announced_noise: float = 0.05
    expected_output_tokens: int = 4000  # used by the cost estimate only


class ModelsFile(Strict):
    models: list[ModelConfig]
    generation: GenerationConfig = GenerationConfig()
    output_root: str = "strategies/llm"


class TopUp(Strict):
    """Third plan: how many usable programs each group needs, and when to give up."""

    targets: dict[Condition, int]
    fresh_conditions: list[Condition]  # only samples from first_index count
    first_index: int
    max_index: int
    pilot: dict[str, int] = {}


class Experiment(Strict):
    """Fields shared by all experiments."""

    name: str
    llm_root: str | None = None  # None keeps generated strategies out
    results_root: str = "results"
    classical: list[str] | None = None  # None means the 14 reference strategies
    turns: int = 200
    noise: list[float] = [0.0]
    jobs: int = -2  # all cores but one


class TournamentConfig(Experiment):
    repetitions: int = 20
    prob_end: float | None = None  # adds a variant with random length


class MoranConfig(Experiment):
    population: int = 20
    repetitions: int = 1000
    payoff_repetitions: int = 50


class NetworkConfig(Experiment):
    classical: list[str] | None = CLASSICAL_SUBSET
    payoff_repetitions: int = 50
    nodes: int = 900  # must be a square
    graphs: list[str]
    betas: list[float] = [0.1, 1.0, 10.0]
    imitation: bool = True
    sum_graphs: list[str] = []  # graphs also run with summed instead of averaged payoffs
    mutation: float = 0.0
    repetitions: int = 30
    generations: int = 500
    invaders: int = 25


class LLMStudyConfig(Experiment):
    repetitions: int = 20
    population: int = 20
    moran_repetitions: int = 1000
    payoff_repetitions: int = 50
    networks: NetworkConfig
    # Samples below this index were read before the second analysis plan: pilot data.
    pilot: dict[str, int] = {}
    max_index: int = 20  # later samples belong to the third plan
    rechecked: bool = False  # also use programs accepted by the corrected checks


class BalancedConfig(LLMStudyConfig):
    first_index: int
    fresh_size: int
    group_size: int
    sizes: list[str]  # larger, smaller


class ProbesConfig(Experiment):
    max_index: int
    rechecked: bool
    first: int  # the comparison of pairs uses P0 samples from this index on
    quiet: int  # new matches without noise, per reference opponent
    noisy: int  # new matches with noise, per reference opponent
    noise_level: float


class LongConfig(Experiment):
    max_index: int
    rechecked: bool
    pilot: dict[str, int]
    checkpoints: list[int]
    networks: NetworkConfig
    generated: NetworkConfig


def load(path: str | Path, model: type[BaseModel]) -> BaseModel:
    return model.model_validate(yaml.safe_load(Path(path).read_text(encoding="utf-8")))
