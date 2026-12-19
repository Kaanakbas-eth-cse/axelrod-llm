import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.name = "LLMStrategy"
        self.long_name = "Large Language Model Strategy"

    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        if self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        if self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.D:
            if self._random.random() < 0.8:
                return axelrod.Action.D
            else:
                return axelrod.Action.C
        if self.history[-1] == axelrod.Action.D and opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        if self.history[-1] == axelrod.Action.D and opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
