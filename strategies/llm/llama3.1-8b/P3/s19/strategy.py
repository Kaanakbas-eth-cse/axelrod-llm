import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        my_history = self.history
        opponent_history = opponent.history
        # If the other player has defected before, defect.
        if len(opponent_history) > 0 and opponent_history[-1] == ax.Action.D:
            return ax.Action.D
        # If this is the first round, cooperate with probability 0.5.
        elif not my_history:
            return ax.Action.C if self._random.random() < 0.5 else ax.Action.D
        # Otherwise, cooperate with probability based on the length of the other's history.
        else:
            # If the other player has cooperated more times than they have defected, cooperate.
            if len([h for h in opponent_history if h == ax.Action.C]) > len([h for h in opponent_history if h == ax.Action.D]):
                return ax.Action.C
            # If the other player has defected more times than they have cooperated, defect.
            elif len([h for h in opponent_history if h == ax.Action.D]) > len([h for h in opponent_history if h == ax.Action.C]):
                return ax.Action.D
            # If the two players have cooperated and defected equally often, defect with a small probability.
            else:
                return ax.Action.D if self._random.random() < 0.1 else ax.Action.C
