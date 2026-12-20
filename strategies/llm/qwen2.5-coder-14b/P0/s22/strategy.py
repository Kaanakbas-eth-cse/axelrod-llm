import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.forgiveness_threshold = 0.1

    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C
        last_opponent_action = opponent.history[-1]
        if last_opponent_action == axelrod.Action.D and self._random.random() > self.forgiveness_threshold:
            return axelrod.Action.D
        return axelrod.Action.C
