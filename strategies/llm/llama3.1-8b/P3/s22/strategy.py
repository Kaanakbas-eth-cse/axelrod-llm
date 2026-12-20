import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if self.history and opponent.history and len(opponent.history) > len(self.history):
            return ax.Action.C
        elif self.history and len(self.history) >= 10:
            return ax.Action.D if self._random.random() < 0.5 else ax.Action.C
        else:
            return ax.Action.C
