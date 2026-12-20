import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        elif any(opponent.history[-i] == axelrod.Action.D for i in range(1, min(5, len(opponent.history) + 1))):
            return axelrod.Action.D
        else:
            return axelrod.Action.C
