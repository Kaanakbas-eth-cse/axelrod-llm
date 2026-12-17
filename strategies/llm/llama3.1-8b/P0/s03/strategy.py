import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if not self.history:
            return ax.Action.C  # Cooperate on the first move
        if self.history[-1] == ax.Action.D:
            return ax.Action.D  # Defect if the opponent defected last turn
        else:
            return ax.Action.C  # Cooperate if the opponent cooperated last turn
