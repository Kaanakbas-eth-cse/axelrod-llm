from axelrod import Player, Action
import random

class LLMStrategy(Player):
    def strategy(self, opponent):
        history_len = min(len(self.history), len(opponent.history))
        cooperative_moves = sum(1 for _ in zip(self.history[-history_len:], opponent.history[-history_len:]) if _ == Action.C)
        random_value = self._random.random()
        threshold = 0.5 + (cooperative_moves / history_len) * 0.2

        if random_value < threshold:
            return Action.C
        else:
            return Action.D
