import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent's history is empty, default to cooperate
        if not opponent.history:
            return axelrod.Action.C
        
        # Calculate the probability of defecting based on the opponent's history
        cooperate_count = opponent.history.count(axelrod.Action.C)
        defect_count = opponent.history.count(axelrod.Action.D)
        if defect_count == 0:
            # If the opponent has never defected, cooperate to maximize mutual cooperation
            return axelrod.Action.C
        defect_probability = defect_count / (cooperate_count + defect_count)
        
        # Make a decision based on the calculated probability
        if self._random.random() < defect_probability:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
