"""Turn a ``Trader`` written for the disguised game into an ``axelrod.Player``."""

import axelrod as axl

from axllm.exchange_api import KEEP, SHARE

TO_ACTION = {SHARE: axl.Action.C, KEEP: axl.Action.D}
TO_MOVE = {axl.Action.C: SHARE, axl.Action.D: KEEP}


def adapt(trader_cls: type) -> type[axl.Player]:
    """SHARE is C and KEEP is D. The trader only ever sees lists of SHARE/KEEP."""

    class DisguisedPlayer(axl.Player):
        classifier = dict(axl.Player.classifier)

        def __init__(self) -> None:
            super().__init__()
            self._trader = trader_cls()
            self._mine: list[str] = []
            self._theirs: list[str] = []

        def strategy(self, opponent: axl.Player) -> axl.Action:
            # Histories only grow during a match, so translate the new turns only.
            for i in range(len(self._mine), len(self.history)):
                self._mine.append(TO_MOVE[self.history[i]])
                self._theirs.append(TO_MOVE[opponent.history[i]])
            self._trader.rng = getattr(self, "_random", None)
            # Copies: the strategy may modify its arguments without corrupting ours.
            move = self._trader.decide(list(self._mine), list(self._theirs))
            return TO_ACTION.get(move, move) if isinstance(move, str) else move

    return DisguisedPlayer
