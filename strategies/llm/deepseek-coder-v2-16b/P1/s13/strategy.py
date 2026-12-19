import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If this is the first round, cooperate
        if not self.history:
            return axelrod.Action.C
        
        # If the opponent has defected in the last two rounds, defect
        if len(opponent.history) >= 2 and opponent.history[-1] == axelrod.Action.D and opponent.history[-2] == axelrod.Action.D:
            return axelrod.Action.D
        
        # Otherwise, cooperate
        return axelrod.Action.C
