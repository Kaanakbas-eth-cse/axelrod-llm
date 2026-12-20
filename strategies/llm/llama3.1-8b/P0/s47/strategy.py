import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            # Start by cooperating
            return ax.Action.C
        else:
            # Mirror the opponent's previous action
            if opponent.history[-1] == ax.Action.C:
                return ax.Action.C
            else:
                return ax.Action.D
