import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent has defected in the last 10 rounds, cooperate
        if len(opponent.history) >= 10 and opponent.history[-10:].count('D') > 0:
            return axelrod.Action.C
        # Otherwise, defect
        return axelrod.Action.D
