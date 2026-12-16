"""Second barrier: run a generated strategy in a subprocess and look at what it does.

Importing axelrod takes about 30 seconds (it inspects the source of its 240 strategies).
One child process therefore stays alive and checks candidates one after the other. It is
killed and replaced when a candidate does not answer in time. The clock starts when the
request is sent to a ready child, so import time never counts against a candidate.
"""

import atexit
import json
import queue
import subprocess
import sys
import threading
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import axelrod as axl
from axelrod.action import Action

from axllm.registry import build_class
from axllm.sandbox import SeededRandom, check_source, contract_for

OPPONENTS = (axl.Cooperator, axl.Defector, axl.TitForTat, axl.Random, axl.Alternator)
TURNS = 200
MAX_MS_PER_MOVE = 5.0
TIMEOUT_S = 60


@dataclass(frozen=True)
class Verdict:
    valid: bool
    reason: str = ""  # short label, used in the rejection table
    detail: str = ""
    ms_per_move: float | None = None


class Rejected(Exception):
    def __init__(self, reason: str, detail: str = "") -> None:
        super().__init__(reason)
        self.reason, self.detail = reason, detail


class Runner:
    """One instance of the candidate with its own copy of the module-level generator.

    Two instances share the stand-in for ``random``. Saving its state between moves keeps
    that from looking like shared state, which is what we want to detect elsewhere.
    """

    def __init__(self, cls: type[axl.Player], rng: SeededRandom, opponent: type, seed: int):
        self.rng, self.seed = rng, seed
        rng.seed(seed)
        self.player = cls()
        self.state = rng.getstate()
        self.opponent = opponent()
        self.elapsed = 0.0
        self._seed_players()

    def _seed_players(self) -> None:
        self.player.set_seed(self.seed)
        self.opponent.set_seed(self.seed + 1)

    def reset(self) -> None:
        self.rng.seed(self.seed)
        self.player.reset()
        self.state = self.rng.getstate()
        self.opponent.reset()
        self._seed_players()

    def step(self) -> Action:
        self.rng.setstate(self.state)
        start = time.perf_counter()
        move = self.player.strategy(self.opponent)
        self.elapsed += time.perf_counter() - start
        self.state = self.rng.getstate()
        if not isinstance(move, Action):
            raise Rejected("invalid_action", repr(move)[:80])
        reply = self.opponent.strategy(self.player)
        self.player.update_history(move, reply)
        self.opponent.update_history(reply, move)
        return move

    def play(self) -> list[Action]:
        moves = [self.step() for _ in range(TURNS)]
        if list(self.player.history) != moves or len(self.opponent.history) != TURNS:
            raise Rejected("history_tampering")
        return moves


def dynamic_check(source: str, condition: str) -> Verdict:
    """Play the candidate and compare transcripts. Raises Rejected on failure."""
    cls, rng = build_class(source, condition, "candidate")
    reference, slowest = {}, 0.0
    for k, opponent in enumerate(OPPONENTS):
        runner = Runner(cls, rng, opponent, 100 + k)
        reference[opponent] = runner.play()
        slowest = max(slowest, 1000 * runner.elapsed / TURNS)
        if slowest > MAX_MS_PER_MOVE:
            raise Rejected("too_slow", f"{slowest:.2f} ms per move")
        runner.reset()
        if runner.play() != reference[opponent]:
            raise Rejected("reset_failure", f"replay differs against {opponent.name}")
    # Interleave two matches. Independent instances must reproduce their solo transcripts.
    pairs = [(axl.Random, 103), (axl.Defector, 101)]
    runners = [Runner(cls, rng, opponent, seed) for opponent, seed in pairs]
    moves: list[list[Action]] = [[], []]
    for _ in range(TURNS):
        for k, runner in enumerate(runners):
            moves[k].append(runner.step())
    for k, (opponent, _) in enumerate(pairs):
        if moves[k] != reference[opponent]:
            raise Rejected("shared_state", f"differs against {opponent.name}")
    return Verdict(True, ms_per_move=round(slowest, 4))


class Worker:
    """A child process that answers one JSON line per request."""

    def __init__(self) -> None:
        self.process: subprocess.Popen | None = None
        self.answers: queue.Queue[str | None] = queue.Queue()

    def _start(self) -> None:
        self.process = subprocess.Popen(
            [sys.executable, "-m", "axllm.validate"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            encoding="utf-8",
        )
        self.answers = queue.Queue()
        threading.Thread(
            target=self._listen, args=(self.process, self.answers), daemon=True
        ).start()
        if self.answers.get(timeout=300) is None:  # the "ready" line
            raise RuntimeError("the validation process did not start")

    @staticmethod
    def _listen(process: subprocess.Popen, answers: queue.Queue) -> None:
        for line in process.stdout:
            answers.put(line)
        answers.put(None)  # the child died

    def stop(self) -> None:
        if self.process is not None:
            self.process.kill()
            self.process.wait()
            self.process = None

    def ask(self, path: Path, condition: str, timeout: float) -> Verdict:
        if self.process is None:
            self._start()
        self.process.stdin.write(json.dumps([str(path), condition]) + "\n")
        self.process.stdin.flush()
        try:
            answer = self.answers.get(timeout=timeout)
        except queue.Empty:
            self.stop()
            return Verdict(False, "timeout", f"no answer after {timeout:g} s")
        if answer is None:
            self.stop()
            return Verdict(False, "crash", "the validation process died")
        return Verdict(**json.loads(answer))


_WORKER = Worker()
atexit.register(_WORKER.stop)


def validate_source(path: Path, condition: str, timeout: float = TIMEOUT_S) -> Verdict:
    """Static rules first, then the dynamic checks in the child process."""
    violations = check_source(path.read_text(encoding="utf-8"), contract_for(condition))
    if violations:
        return Verdict(False, violations[0].rule, "; ".join(map(str, violations)))
    return _WORKER.ask(path, condition, timeout)


def _check(path: str, condition: str) -> Verdict:
    try:
        return dynamic_check(Path(path).read_text(encoding="utf-8"), condition)
    except Rejected as rejected:
        return Verdict(False, rejected.reason, rejected.detail)
    except Exception as error:  # noqa: BLE001 - anything the candidate raises is a rejection
        return Verdict(False, "exception", f"{type(error).__name__}: {error}"[:300])


def _serve() -> None:
    print("ready", flush=True)
    for line in sys.stdin:
        print(json.dumps(asdict(_check(*json.loads(line)))), flush=True)


if __name__ == "__main__":
    _serve()
