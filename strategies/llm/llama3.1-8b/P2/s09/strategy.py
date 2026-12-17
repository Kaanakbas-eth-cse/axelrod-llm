import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if opponent.history:
            if opponent.history[-1] == ax.Action.D:
                return ax.Action.C
            else:
                return ax.Action.D
        else:
            return ax.Action.C
