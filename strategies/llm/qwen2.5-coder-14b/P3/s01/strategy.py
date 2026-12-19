import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.strategy_name = "LLMStrategy"

    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C
        else:
            return opponent.history[-1]
