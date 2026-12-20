import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if opponent.history[-1] == ax.Action.C:
            return ax.Action.C
        else:
            return ax.Action.D
