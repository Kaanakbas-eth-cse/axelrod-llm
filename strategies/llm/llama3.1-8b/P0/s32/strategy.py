import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        history = self.history
        if len(history) < 2:
            return ax.Action.C
        else:
            if history[-1] == ax.Action.C:
                return ax.Action.C
            else:
                return ax.Action.D
