import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return ax.Action.C  # Cooperate on the first move
        else:
            if opponent.history[-1] == ax.Action.C:
                return ax.Action.C
            else:
                return ax.Action.D
