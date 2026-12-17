import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if self.history[1:] == [ax.Action.C] * len(self.history[1:]) and \
           opponent.history[1:] == [ax.Action.C] * len(opponent.history[1:]):
            return ax.Action.C
        elif self.history and self.history[-1] == ax.Action.C:
            return ax.Action.C
        else:
            return ax.Action.D
