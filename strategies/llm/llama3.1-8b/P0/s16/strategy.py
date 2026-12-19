import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return ax.Action.C
        elif ax.Action.D in opponent.history:
            return ax.Action.D
        else:
            return ax.Action.C
