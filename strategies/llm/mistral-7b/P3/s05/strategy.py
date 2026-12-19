from axelrod import Action, Player
import math, random

class LLMStrategy(Player):

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        history_len = min(len(self.history), len(opponent.history))

        if all(action == Action.C for action in self.history[-history_len:]) and \
                any(action == Action.D for action in opponent.history[-history_len:]):
            return Action.D

        if all(action == Action.D for action in self.history[-history_len:]) and \
                all(action == Action.C for action in opponent.history[-history_len:]):
            return Action.C

        if self._random.random() < 0.5:
            return Action.C
        else:
            return Action.D
