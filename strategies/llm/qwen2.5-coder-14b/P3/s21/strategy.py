import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Start by cooperating
        if not self.history:
            return axelrod.Action.C
        # Mirror the opponent's last move
        last_opponent_action = opponent.history[-1]
        if self._random.random() < 0.05:
            # Small probability of random defection
            return last_opponent_action.flip()
        return last_opponent_action
