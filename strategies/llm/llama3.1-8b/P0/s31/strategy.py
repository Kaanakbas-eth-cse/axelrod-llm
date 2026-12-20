import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # If it's the first round, cooperate
        if len(self.history) == 0:
            return ax.Action.C

        # If opponent has cooperated twice, defect
        if len(self.history) > 2 and self.history[-1] == ax.Action.C and self.history[-2] == ax.Action.C:
            return ax.Action.D

        # Adapt to opponent's behavior
        if opponent.history[-1] == ax.Action.C:
            if len(opponent.history) > 1 and opponent.history[-2] == ax.Action.D:
                return ax.Action.D
            else:
                return ax.Action.C
        else:
            return ax.Action.D
