from axelrod import Player, Action
import random, math

class LLMStrategy(Player):
    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        self.history = self.history or []
        self._history = self.history[-3:]

        # Start cooperating if the opponent has been cooperative in the last 3 rounds
        if all(action == Action.C for action in self._history):
            return Action.C

        # If the opponent has ever defected, defect until they switch back to cooperate
        if any(action == Action.D for action in self._history):
            return Action.D

        # If the opponent's history is not known, cooperate
        return Action.C
