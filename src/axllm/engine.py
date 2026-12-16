"""The only place where matches are played. Every experiment goes through here."""

from collections.abc import Iterable
from dataclasses import dataclass

import axelrod as axl
from axelrod.action import Action

from axllm.registry import Spec, make_player
from axllm.seeds import derive_seed

GAME = axl.Game(r=3, s=0, t=5, p=1)
# axelrod tells players the match length and the noise level. The prompt says the length
# is unknown, and only P3 announces noise, so hide both.
HIDDEN = {"length": float("inf"), "game": GAME, "noise": 0}


@dataclass(frozen=True)
class MatchResult:
    """Per-turn averages of one match."""

    score_a: float
    score_b: float
    coop_a: float
    coop_b: float
    mutual_coop: float
    turns: int


def play_actions(
    a: Spec,
    b: Spec,
    seed: int,
    turns: int | None,
    noise: float = 0.0,
    prob_end: float | None = None,
) -> list[tuple[Action, Action]]:
    """Play one match and return the actions as carried out, i.e. after noise."""
    players = (
        make_player(a, derive_seed(seed, "a")),
        make_player(b, derive_seed(seed, "b")),
    )
    match = axl.Match(
        players,
        turns=turns,
        prob_end=prob_end,
        noise=noise,
        game=GAME,
        match_attributes=HIDDEN,
        seed=seed,
    )
    return match.play()


def summarise(actions: list[tuple[Action, Action]]) -> MatchResult:
    n = len(actions)
    scores = [GAME.score(pair) for pair in actions]
    c = Action.C
    return MatchResult(
        score_a=float(sum(s[0] for s in scores)) / n,
        score_b=float(sum(s[1] for s in scores)) / n,
        coop_a=sum(x is c for x, _ in actions) / n,
        coop_b=sum(y is c for _, y in actions) / n,
        mutual_coop=sum(x is c and y is c for x, y in actions) / n,
        turns=n,
    )


def is_deterministic(a: Spec, b: Spec) -> bool:
    return not any(make_player(s, 0).classifier["stochastic"] for s in (a, b))


def play_repeated(
    a: Spec,
    b: Spec,
    repetitions: Iterable[int],
    label: str,
    turns: int | None = 200,
    noise: float = 0.0,
    prob_end: float | None = None,
) -> list[MatchResult]:
    """Play a pair several times. Seeds depend on the label, the pair and the repetition."""
    repetitions = list(repetitions)
    if noise == 0 and prob_end is None and is_deterministic(a, b):
        result = summarise(play_actions(a, b, 0, turns))
        return [result] * len(repetitions)
    return [
        summarise(
            play_actions(a, b, derive_seed(label, a.id, b.id, noise, r), turns, noise, prob_end)
        )
        for r in repetitions
    ]
