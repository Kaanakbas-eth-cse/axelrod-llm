"""First barrier against generated code: static rules, then a restricted namespace.

This filters mistakes and known ways of cheating. It is not a security boundary
against a determined attacker; see NOTES.md.
"""

import ast
import builtins
import math
import random
from dataclasses import dataclass

import axelrod as axl

from axllm import exchange_api

ALLOWED_IMPORTS = {"axelrod", "math", "random"}
OPPONENT_ATTRS = {"history", "cooperations", "defections"}
FORBIDDEN_NAMES = {
    "open", "exec", "eval", "compile", "globals", "locals", "vars", "dir", "input", "print",
    "breakpoint", "setattr", "delattr", "memoryview", "help", "exit", "quit",
}  # fmt: skip
HISTORY_MUTATORS = {"append", "extend", "reset", "flip_plays", "pop", "clear", "insert"}
RANDOM_FORBIDDEN = {"SystemRandom", "seed", "setstate"}
# random.Random() without a seed is accepted: it returns the generator the engine controls.
# axl.strategies leaves out the library's cheaters (MindReader and the like).
AXELROD_NAMES = {"Action", "Player"} | {s.__name__ for s in axl.strategies}
AXELROD_SUBMODULES = {"axelrod.action", "axelrod.player"}

SAFE_BUILTINS = {
    name: getattr(builtins, name)
    for name in (
        "abs all any bool dict divmod enumerate filter float frozenset getattr hasattr hash int "
        "isinstance issubclass iter len list map max min next object pow property range repr "
        "reversed round set slice sorted staticmethod classmethod str sum super tuple type zip "
        "True False None NotImplementedError ValueError TypeError IndexError KeyError "
        "ZeroDivisionError AttributeError StopIteration Exception __build_class__"
    ).split()
}


@dataclass(frozen=True)
class Violation:
    rule: str
    line: int
    detail: str

    def __str__(self) -> str:
        return f"{self.rule} (line {self.line}): {self.detail}"


@dataclass(frozen=True)
class Contract:
    """What a generated class must look like."""

    class_name: str
    base: str
    method: str
    imports: frozenset[str]


PLAYER = Contract("LLMStrategy", "Player", "strategy", frozenset(ALLOWED_IMPORTS))
TRADER = Contract("MyTrader", "Trader", "decide", frozenset({"exchange", "math", "random"}))


def contract_for(condition: str) -> Contract:
    return TRADER if condition == "P4" else PLAYER


def _is_dunder(name: str) -> bool:
    return name.startswith("__") and name.endswith("__")


def _opponent_params(tree: ast.Module) -> dict[ast.FunctionDef, set[str]]:
    """Find every parameter that can hold the opponent.

    ``strategy`` receives it as second argument; helpers receive it when they are
    called with it. Iterate until no new parameter is found.
    """
    functions = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
    tainted: dict[ast.FunctionDef, set[str]] = {f: set() for f in functions}
    for f in functions:
        if f.name == "strategy" and len(f.args.args) > 1:
            tainted[f].add(f.args.args[1].arg)
    changed = True
    while changed:
        changed = False
        for caller in functions:
            for call in (n for n in ast.walk(caller) if isinstance(n, ast.Call)):
                bound = isinstance(call.func, ast.Attribute)
                name = call.func.attr if bound else getattr(call.func, "id", None)
                for target in (f for f in functions if f.name == name):
                    params = [a.arg for a in target.args.args]
                    static = any(
                        isinstance(d, ast.Name) and d.id == "staticmethod"
                        for d in target.decorator_list
                    )
                    if bound and not static:
                        params = params[1:]
                    passed = list(zip(params, call.args, strict=False))
                    passed += [(k.arg, k.value) for k in call.keywords if k.arg]
                    for param, value in passed:
                        is_opponent = isinstance(value, ast.Name) and value.id in tainted[caller]
                        if is_opponent and param not in tainted[target]:
                            tainted[target].add(param)
                            changed = True
    return tainted


def _check_opponent(tree: ast.Module) -> list[Violation]:
    """The opponent may be read through three attributes, or handed to a local function."""
    found = []
    tainted = _opponent_params(tree)
    local_functions = {f.name for f in tainted}
    for function, names in tainted.items():
        allowed: set[int] = set()
        for node in ast.walk(function):
            if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
                if node.value.id in names:
                    allowed.add(id(node.value))
                    if node.attr not in OPPONENT_ATTRS:
                        found.append(Violation("opponent_attribute", node.lineno, node.attr))
            if isinstance(node, ast.Call):
                callee = getattr(node.func, "attr", getattr(node.func, "id", None))
                if callee in local_functions:
                    allowed.update(id(a) for a in node.args)
                    allowed.update(id(k.value) for k in node.keywords)
        for node in ast.walk(function):
            if isinstance(node, ast.Name) and node.id in names and id(node) not in allowed:
                found.append(Violation("opponent_escape", node.lineno, node.id))
    return found


def _check_imports(node: ast.AST, contract: Contract) -> list[Violation]:
    found = []
    if isinstance(node, ast.Import):
        for alias in node.names:
            if alias.name not in contract.imports:
                found.append(Violation("forbidden_import", node.lineno, alias.name))
    if isinstance(node, ast.ImportFrom):
        module = node.module or "."
        if "axelrod" in contract.imports and module in AXELROD_SUBMODULES:
            module = "axelrod"
        if node.level or module not in contract.imports:
            return [Violation("forbidden_import", node.lineno, module)]
        for alias in node.names:
            if module == "axelrod" and alias.name not in AXELROD_NAMES:
                found.append(Violation("forbidden_axelrod_name", node.lineno, alias.name))
            if module == "random" and alias.name in RANDOM_FORBIDDEN:
                found.append(Violation("unseeded_random", node.lineno, alias.name))
    return found


def _module_aliases(tree: ast.Module, module: str) -> set[str]:
    return {
        a.asname or a.name
        for n in ast.walk(tree)
        if isinstance(n, ast.Import)
        for a in n.names
        if a.name == module
    }


def _root(node: ast.AST) -> str | None:
    """Name at the start of a chain such as ``a.b.c``."""
    while isinstance(node, ast.Attribute):
        node = node.value
    return node.id if isinstance(node, ast.Name) else None


def _check_node(node: ast.AST, aliases: dict[str, set[str]]) -> list[Violation]:
    line = getattr(node, "lineno", 0)
    if isinstance(node, ast.Name):
        if node.id in FORBIDDEN_NAMES:
            return [Violation("forbidden_call", line, node.id)]
        if _is_dunder(node.id):
            return [Violation("dunder", line, node.id)]
    if isinstance(node, ast.Global):
        return [Violation("global_statement", line, ", ".join(node.names))]
    if isinstance(node, ast.Call) and getattr(node.func, "id", None) in {"getattr", "hasattr"}:
        name = node.args[1] if len(node.args) > 1 else None
        literal = isinstance(name, ast.Constant) and isinstance(name.value, str)
        if not literal or _is_dunder(name.value):
            return [Violation("dynamic_attribute", line, node.func.id)]
    if isinstance(node, ast.Call) and (node.args or node.keywords):
        name = getattr(node.func, "attr", getattr(node.func, "id", None))
        if name == "Random" and _root(node.func) in aliases["random"] | {"Random"}:
            return [Violation("unseeded_random", line, "Random with a seed of its own")]
    if isinstance(node, ast.Attribute):
        owner = node.value
        if isinstance(node.ctx, ast.Store) and _root(node) in aliases["axelrod"] | AXELROD_NAMES:
            return [Violation("library_mutation", line, node.attr)]
        if _is_dunder(node.attr):
            super_init = (
                node.attr == "__init__"
                and isinstance(owner, ast.Call)
                and getattr(owner.func, "id", None) == "super"
            )
            if not super_init:
                return [Violation("dunder", line, node.attr)]
        if node.attr in HISTORY_MUTATORS and getattr(owner, "attr", None) == "history":
            return [Violation("history_mutation", line, node.attr)]
        if isinstance(owner, ast.Name):
            if owner.id in aliases["axelrod"] and node.attr not in AXELROD_NAMES:
                return [Violation("forbidden_axelrod_name", line, node.attr)]
            if owner.id in aliases["random"] and node.attr in RANDOM_FORBIDDEN:
                return [Violation("unseeded_random", line, node.attr)]
    return []


def _check_contract(tree: ast.Module, contract: Contract) -> list[Violation]:
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and node.name == contract.class_name:
            bases = {getattr(b, "attr", getattr(b, "id", None)) for b in node.bases}
            if contract.base not in bases:
                return [Violation("wrong_base_class", node.lineno, str(sorted(map(str, bases))))]
            methods = {n.name for n in node.body if isinstance(n, ast.FunctionDef)}
            if contract.method not in methods:
                return [Violation("missing_method", node.lineno, contract.method)]
            return []
    return [Violation("missing_class", 0, contract.class_name)]


def check_source(source: str, contract: Contract = PLAYER) -> list[Violation]:
    """Apply every static rule and return all violations found."""
    try:
        tree = ast.parse(source)
    except SyntaxError as error:
        return [Violation("syntax_error", error.lineno or 0, error.msg)]
    aliases = {m: _module_aliases(tree, m) for m in ("axelrod", "random")}
    found = _check_contract(tree, contract)
    for node in ast.walk(tree):
        found += _check_imports(node, contract)
        found += _check_node(node, aliases)
    if contract is PLAYER:
        found += _check_opponent(tree)
    return found


class SeededRandom(random.Random):
    """Stands in for the ``random`` module, so that the engine controls its seed."""

    def Random(self) -> "SeededRandom":  # noqa: N802 - same name as in the module
        return self


def _complete_history() -> None:
    """The prompt calls histories lists. Give axelrod's class the reading methods of a list
    that it lacks. Nothing existing changes."""
    history = axl.history.History
    history.count = lambda self, action: self._plays.count(action)
    history.index = lambda self, *args: self._plays.index(*args)
    history.__add__ = lambda self, other: self._plays + list(other)
    history.__radd__ = lambda self, other: list(other) + self._plays


_complete_history()


def uses_randomness(source: str) -> bool:
    """True when the code names a random source. Decides the ``stochastic`` flag."""
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Attribute) and node.attr in {"_random", "rng"}:
            return True
        if isinstance(node, ast.Import) and any(a.name == "random" for a in node.names):
            return True
        if isinstance(node, ast.ImportFrom) and node.module == "random":
            return True
        # A library strategy used inside may be random; assume so.
        if isinstance(node, ast.Attribute | ast.Name):
            name = node.attr if isinstance(node, ast.Attribute) else node.id
            if name in AXELROD_NAMES - {"Action", "Player"}:
                return True
    return False


def load_class(source: str, contract: Contract = PLAYER) -> tuple[type, SeededRandom]:
    """Execute checked source with few builtins. Returns the class and its random source."""
    violations = check_source(source, contract)
    if violations:
        raise ValueError(str(violations[0]))
    rng = SeededRandom(0)
    modules = {"axelrod": axl, "math": math, "random": rng, "exchange": exchange_api}
    modules |= {"axelrod.action": axl.action, "axelrod.player": axl.player}

    def guarded_import(name, globals=None, locals=None, fromlist=(), level=0):
        if level or name not in modules:
            raise ImportError(name)
        return modules[name]

    namespace = {
        "__builtins__": {**SAFE_BUILTINS, "__import__": guarded_import},
        "__name__": "llm_strategy",
    }
    exec(compile(source, "<llm strategy>", "exec"), namespace)  # noqa: S102
    return namespace[contract.class_name], rng
