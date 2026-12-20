from axelrod import Player, Action
import math, random

class LLMStrategy(Player):
    name = "LLM Strategy"

    def strategy(self, opponent):
        """
        Always cooperate for the first 50 moves, then respond to the opponent's
        previous move for the remaining rounds.
        """
        self._history = self.history if self.history else []
        if len(self._history) < 50:
            return Action.C
        else:
            return self._history[-1] if self._history[-1] == opponent.latest_action else Action.D
