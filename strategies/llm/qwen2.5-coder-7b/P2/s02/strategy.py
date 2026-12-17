import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:  # If it's the first round
            return axelrod.Action.C
        else:
            return opponent.history[-1]
