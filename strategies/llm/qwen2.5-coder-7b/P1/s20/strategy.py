import axelrod as axl

class LLMStrategy(axl.Player):
    def __init__(self):
        super().__init__()
        self.coop_probability = 0.5

    def strategy(self, opponent):
        if not opponent.history:
            return axl.Action.C

        opponent_coop_ratio = opponent.cooperations / len(opponent.history)
        if opponent_coop_ratio > 0.7:
            self.coop_probability = min(0.9, self.coop_probability * 1.1)
        else:
            self.coop_probability = max(0.1, self.coop_probability * 0.9)

        return axl.Action.C if self._random.random() < self.coop_probability else axl.Action.D
