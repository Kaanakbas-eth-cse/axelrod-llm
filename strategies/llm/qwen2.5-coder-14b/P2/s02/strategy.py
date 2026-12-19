import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.cooperation_rate_threshold = 0.7
        self.randomness_factor = 0.1

    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C

        cooperation_rate = opponent.cooperations / len(opponent.history)
        if cooperation_rate > self.cooperation_rate_threshold:
            if self._random.random() < self.randomness_factor:
                return axelrod.Action.D
            else:
                return axelrod.Action.C
        else:
            return axelrod.Action.D

    def reset(self):
        super().reset()
        self.cooperation_rate_threshold = 0.7
        self.randomness_factor = 0.1
