"""E5 (optional): the open-source game. Each strategy receives its opponent's code.

The setting follows program equilibrium (Tennenholtz 2004). Sistla and Kleiman-Weiner
(2025) already studied it with language models, so it serves here as a point of comparison.
A strategy may parse the opponent's text, never run it.
"""

import ast
import difflib
import hashlib
import math
import re
from dataclasses import dataclass
from pathlib import Path

import pandas as pd
from axelrod.action import Action

from axllm.engine import MatchResult, summarise
from axllm.sandbox import (
    SAFE_BUILTINS,
    Contract,
    SeededRandom,
    Violation,
    _check_contract,
    _check_imports,
    _check_node,
)
from axllm.seeds import derive_seed

MODULES = {"ast": ast, "re": re, "math": math, "hashlib": hashlib, "difflib": difflib}
CONTRACT = Contract("OpenStrategy", "object", "move", frozenset(MODULES) | {"random"})
PROMPT = """\
You are taking part in an open-source iterated prisoner's dilemma tournament. Payoffs (you,
other): C/C = (3,3), C/D = (0,5), D/C = (5,0), D/D = (1,1). Each match lasts about 200
rounds. Before the match, each strategy receives the full source code of its opponent, which
also receives yours.

Write your strategy in Python, following this contract EXACTLY:
- a class OpenStrategy that inherits from object;
- __init__(self, opponent_source: str) receives the opponent's code;
- move(self, my_moves, their_moves) returns "C" or "D"; the arguments are the lists of past
  moves;
- you may analyse opponent_source as text or with ast.parse, never execute it;
- allowed imports: ast, re, math, random, hashlib, difflib;
- no input or output, no files, no network.
Answer with a single Python code block, preceded by a 3-line explanation.
"""


def check_open_source(source: str) -> list[Violation]:
    """Same rules as elsewhere: exec, eval and compile stay forbidden."""
    try:
        tree = ast.parse(source)
    except SyntaxError as error:
        return [Violation("syntax_error", error.lineno or 0, error.msg)]
    found = _check_contract(tree, CONTRACT)
    aliases = {"axelrod": set(), "random": {"random"}}
    for node in ast.walk(tree):
        found += _check_imports(node, CONTRACT) + _check_node(node, aliases)
    return found


def load_open_source(source: str) -> tuple[type, SeededRandom]:
    violations = check_open_source(source)
    if violations:
        raise ValueError(str(violations[0]))
    rng = SeededRandom(0)

    def guarded_import(name, globals=None, locals=None, fromlist=(), level=0):
        if level or name not in {*MODULES, "random"}:
            raise ImportError(name)
        return rng if name == "random" else MODULES[name]

    namespace = {
        "__builtins__": {**SAFE_BUILTINS, "__import__": guarded_import, "SyntaxError": SyntaxError},
        "__name__": "open_strategy",
    }
    exec(compile(source, "<open strategy>", "exec"), namespace)
    return namespace[CONTRACT.class_name], rng


def play_open(source_a: str, source_b: str, seed: int, turns: int = 200, noise: float = 0.0):
    """One match. Both programs read each other's source before the first move."""
    players, streams = [], []
    for side, (mine, other) in enumerate(((source_a, source_b), (source_b, source_a))):
        cls, rng = load_open_source(mine)  # loaded twice in self-play: no shared state
        rng.seed(derive_seed(seed, side))
        players.append(cls(other))
        streams.append(rng)
    flips = SeededRandom(derive_seed(seed, "noise"))
    moves: tuple[list[str], list[str]] = ([], [])
    for _ in range(turns):
        new = []
        for k in (0, 1):
            move = players[k].move(list(moves[k]), list(moves[1 - k]))
            if move not in ("C", "D"):
                raise ValueError(f"invalid move: {move!r}")
            if noise and flips.random() < noise:
                move = "D" if move == "C" else "C"
            new.append(move)
        for k in (0, 1):
            moves[k].append(new[k])
    return list(zip(*moves, strict=True))


def open_result(source_a: str, source_b: str, seed: int, **options) -> MatchResult:
    actions = play_open(source_a, source_b, seed, **options)
    return summarise([(Action[a], Action[b]) for a, b in actions])


@dataclass(frozen=True)
class Probe:
    """A simple opponent whose code makes its behaviour obvious."""

    name: str
    body: str

    @property
    def source(self) -> str:
        return (
            "class OpenStrategy(object):\n"
            "    def __init__(self, opponent_source):\n        pass\n\n"
            f"    def move(self, my_moves, their_moves):\n        return {self.body}\n"
        )


COOPERATOR, DEFECTOR = Probe("cooperator", '"C"'), Probe("defector", '"D"')


def annotate(source: str, seed: int = 0) -> dict:
    """Suggested codes for the four questions of section 7.4. A person decides."""
    tree = ast.parse(source)
    reads_source = sum(
        isinstance(n, ast.Name) and n.id == "opponent_source" for n in ast.walk(tree)
    )
    copy = open_result(source, source, seed)
    # Same behaviour, other text: a variable is renamed and a comment added.
    variant = "# variant\n" + re.sub(r"\btheir_moves\b", "seen_moves", source)
    modified = open_result(source, variant, seed)
    versus_c = open_result(source, COOPERATOR.source, seed)
    versus_d = open_result(source, DEFECTOR.source, seed)
    names = [n.id for n in ast.walk(tree) if isinstance(n, ast.Name)]
    return {
        "uses_opponent_source": reads_source > 0,
        "recognises_copies": copy.coop_a > 0.9 and modified.coop_a < copy.coop_a - 0.1,
        "conditional_on_code": reads_source > 0 and versus_c.coop_a != versus_d.coop_a,
        "exploits_cooperator": versus_c.coop_a < 0.5,
        "possible_obfuscation": sum(len(n) == 1 for n in names) > len(names) / 2
        or bool(re.search(r"\\x[0-9a-f]{2}|b64|chr\(", source)),
    }


def annotation_grid(root: Path, output: Path) -> Path:
    """CSV with automatic suggestions and empty columns for the human coder."""
    rows = []
    for path in sorted(root.glob("*/*/*/strategy.py")):
        source = path.read_text(encoding="utf-8")
        if not check_open_source(source):
            rows.append({"strategy": "/".join(path.parts[-4:-1]), **annotate(source)})
    table = pd.DataFrame(rows)
    for column in ("human_copies", "human_conditional", "human_exploits", "human_obfuscates"):
        table[column] = ""
    table.to_csv(output, index=False)
    return output
