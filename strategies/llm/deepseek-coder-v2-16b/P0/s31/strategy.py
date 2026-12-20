import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not hasattr(self, 'history'):
            self.history = []
        
        # If opponent's history is empty, cooperate to start
        if not opponent.history:
            return axelrod.Action.C
        
        # Check opponent's last action
        if opponent.history[-1] == axelrod.Action.C:
            # If opponent cooperated last round, cooperate with probability 0.9
            if self._random.random() < 0.9:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        else:
            # If opponent defected last round, always defect
            return axelrod.Action.D
