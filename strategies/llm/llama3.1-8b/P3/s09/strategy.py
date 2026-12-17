import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        my_history = self.history
        their_history = opponent.history
        if len(their_history) < 2:
            return ax.Action.C
        else:
            last_round = their_history[-2:]
            if last_round == [ax.Action.D, ax.Action.D]:
                if random.random() < 0.1:
                    return ax.Action.C
                else:
                    return ax.Action.D
            else:
                if random.random() < 0.05:
                    return ax.Action.C
                else:
                    return ax.Action.D
