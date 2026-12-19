import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        last_opponent_action = opponent.history[-1]
        # Introduce a small probability of action flipping due to noise
        if self._random.random() < 0.05:
            return axelrod.Action.D if last_opponent_action == axelrod.Action.C else axelrod.Action.C
        return last_opponent_action
