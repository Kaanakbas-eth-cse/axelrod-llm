import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # If opponent has always cooperated, we should too
        if len(opponent.history) > 0 and opponent.history[-1] == ax.Action.C:
            return ax.Action.C

        # If opponent has never cooperated, we defect
        if len(opponent.history) == 0 or opponent.history[-1] != ax.Action.C:
            return ax.Action.D

        # Otherwise, flip our previous action
        if self.history:
            return ax.Action.C if self.history[-1] == ax.Action.C else ax.Action.D
        else:
            # If no previous actions, cooperate
            return ax.Action.C
