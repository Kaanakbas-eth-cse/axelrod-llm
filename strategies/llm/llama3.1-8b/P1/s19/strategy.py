import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        """Return C (cooperate) or D (defect)"""
        if len(opponent.history) < 10:
            return ax.Action.C
        else:
            opponent_history = opponent.history[-10:]
            if opponent_history.count(ax.Action.D) > 5:
                return ax.Action.D
            else:
                return ax.Action.C
