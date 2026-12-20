import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C  # Cooperate on the first move
        if len(opponent.history) == 0:
            return axelrod.Action.C  # Cooperate on the first move if opponent is unknown
        
        # Check if opponent's history contains 'D' (defect)
        if 'D' in opponent.history:
            # If opponent has defected at any point, always defect
            return axelrod.Action.D
        else:
            # Otherwise, cooperate unless opponent has defected in a previous round
            if 'D' in self.history:
                return axelrod.Action.D
            else:
                return axelrod.Action.C
