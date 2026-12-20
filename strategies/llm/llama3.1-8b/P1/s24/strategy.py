import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0 or len(self.history) == 0:
            # No history, cooperate
            return axelrod.Action.C
        elif self.history[-1] == axelrod.Action.D and opponent.history[-1] == axelrod.Action.D:
            # Both opponents have defected, defect
            return axelrod.Action.D
        elif opponent.history[-1] == axelrod.Action.D:
            # Opponent has defected, cooperate
            return axelrod.Action.C
        else:
            # Both opponents have cooperated or this is the first round, cooperate
            return axelrod.Action.C
