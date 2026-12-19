import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        """
        Strategy: Cooperate on the first round, then mirror opponent's last action.
        """
        if not self.history:
            return ax.Action.C  # First round: cooperate
        else:
            last_opponent_action = opponent.history[-1]
            return last_opponent_action if last_opponent_action != ax.Action.C else ax.Action.D
