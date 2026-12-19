"""Describe strategies by small picklable records and build players from them."""

import json
from dataclasses import dataclass
from functools import cache
from pathlib import Path

import axelrod as axl

from axllm.disguise import adapt
from axllm.sandbox import SeededRandom, contract_for, load_class, uses_randomness

# Reference set of section 7.1, under the names used by axelrod 4.14.
CLASSICAL = {
    "TitForTat": axl.TitForTat,
    "GTFT": axl.GTFT,
    "WinStayLoseShift": axl.WinStayLoseShift,
    "TitFor2Tats": axl.TitFor2Tats,
    "Grudger": axl.Grudger,
    "Cooperator": axl.Cooperator,
    "Defector": axl.Defector,
    "Random": axl.Random,
    "Alternator": axl.Alternator,
    "SuspiciousTitForTat": axl.SuspiciousTitForTat,
    "Prober": axl.Prober,
    "Gradual": axl.Gradual,
    "ZDExtort2": axl.ZDExtort2,
    "ZDGTFT2": axl.ZDGTFT2,
}


@dataclass(frozen=True)
class Spec:
    """Enough to rebuild a player in another process."""

    id: str
    path: str | None = None  # None for classical strategies
    model: str = "classical"
    condition: str = "-"

    @property
    def is_llm(self) -> bool:
        return self.path is not None


def build_class(source: str, condition: str, name: str) -> tuple[type[axl.Player], SeededRandom]:
    """Load generated source as a Player with a unique name and a correct stochastic flag.

    Both matter to axelrod. Its match cache compares players by name and attributes, so
    two strategies both called "LLMStrategy" could share results. It also only gives a
    random generator to players declared stochastic.
    """
    cls, rng = load_class(source, contract_for(condition))
    if condition == "P4":
        cls = adapt(cls)
    cls.name = name
    cls.classifier = {
        "memory_depth": float("inf"),
        "long_run_time": False,
        "inspects_source": False,
        "manipulates_source": False,
        "manipulates_state": False,
        "stochastic": uses_randomness(source),
    }
    return cls, rng


@cache
def _load(spec: Spec) -> tuple[type[axl.Player], SeededRandom | None]:
    if spec.path is None:
        return CLASSICAL[spec.id], None
    source = (Path(spec.path) / "strategy.py").read_text(encoding="utf-8")
    return build_class(source, spec.condition, spec.id)


def make_player(spec: Spec, module_seed: int) -> axl.Player:
    """Fresh player. ``module_seed`` seeds strategies that use the random module."""
    cls, rng = _load(spec)
    if rng is not None:
        rng.seed(module_seed)
    return cls()


def classical_specs(names: list[str] | None = None) -> list[Spec]:
    return [Spec(n) for n in (names or CLASSICAL)]


def llm_specs(
    root: str | Path | None, max_index: int | None = None, rechecked: bool = False
) -> list[Spec]:
    """All generated strategies under ``root`` whose validation succeeded."""
    specs: list[Spec] = []
    if root is None:
        return specs
    for meta_path in sorted(Path(root).glob("*/*/*/meta.json")):
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        if max_index is not None and int(meta["sample_id"][1:]) >= max_index:
            continue
        accepted = rechecked and meta.get("recheck", {}).get("status") == "valid"
        if meta["status"] == "valid" or accepted:
            name = f"{meta['model']}/{meta['condition']}/{meta['sample_id']}"
            folder = meta_path.parent.as_posix()
            specs.append(Spec(name, folder, meta["model"], meta["condition"]))
    return specs
