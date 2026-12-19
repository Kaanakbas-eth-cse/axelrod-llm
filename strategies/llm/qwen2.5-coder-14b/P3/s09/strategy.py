import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.cooperation_rate = 0.8

    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C

        cooperation_ratio = opponent.cooperations / len(opponent.history)
        if cooperation_ratio > self.cooperation_rate:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
