from random import random
from axelrod import Player, Action

class LLMStrategy(Player):
    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))
        if history_length < 5:
            return Action.C

        cooperative_actions = sum([1 for r in range(history_length) if self.history[r] == opponent.history[r] == Action.C])
        cooperative_frequency = cooperative_actions / history_length if history_length > 0 else 0

        if cooperative_frequency > 0.8:
            return Action.C
        elif cooperative_frequency < 0.2:
            return Action.D
        else:
            return Action(random.choice([Action.C, Action.D]))
