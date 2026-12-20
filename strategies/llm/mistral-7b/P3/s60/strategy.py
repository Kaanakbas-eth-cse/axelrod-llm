from axelrod import Player, Action
import random

class LLMStrategy(Player):
    name = "LLM"

    def strategy(self, opponent):
        history_self = self.history[-100:]
        history_opponent = opponent.history[-100:]

        coop_self = sum([action == Action.C for action in history_self])
        coop_opponent = sum([action == Action.C for action in history_opponent])

        if coop_self + coop_opponent >= 80:
            return Action.C

        self._random.random() > 0.8 and return Action.D
