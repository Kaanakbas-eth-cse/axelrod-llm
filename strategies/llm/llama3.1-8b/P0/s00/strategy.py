import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # If this is the first round, cooperate
        if len(self.history) == 0:
            return ax.Action.C
        
        # Mirror the opponent's last action, with a small chance of randomizing
        my_last_action = self.history[-1]
        opponent_last_action = opponent.history[-1]
        if self._random.random() < 0.2:  # 20% chance of randomizing
            return ax.Action.C if self._random.random() < 0.5 else ax.Action.D
        return my_last_action if my_last_action == opponent_last_action else ax.Action.C
