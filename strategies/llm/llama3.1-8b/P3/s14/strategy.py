import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # if opponent has mostly defected, defect to punish
        if sum(1 for a in opponent.history[-10:] if a == ax.Action.D) > 5:
            return ax.Action.D

        # if opponent has mostly cooperated, cooperate to reciprocate
        elif sum(1 for a in opponent.history[-10:] if a == ax.Action.C) > 5:
            return ax.Action.C

        # if random, choose C with probability 0.55 and D otherwise
        else:
            return ax.Action.C if self._random.random() < 0.55 else ax.Action.D
