import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        opponent_history = opponent.history
        if len(opponent_history) > 0 and opponent_history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        return axelrod.Action.C
