import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if not self.history:
            # Cooperate on the first move
            return ax.Action.C
        else:
            # Mirror the opponent's previous move
            if opponent.history[-1] == ax.Action.C:
                return ax.Action.C
            else:
                return ax.Action.D
