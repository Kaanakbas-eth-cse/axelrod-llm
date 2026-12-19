import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Start by cooperating
        if not self.history:
            return axelrod.Action.C
        
        # Mirror the opponent's last move with a small probability of random defection
        if opponent.history[-1] == axelrod.Action.C:
            if random.random() < 0.05:  # 5% chance to defect
                return axelrod.Action.D
            else:
                return axelrod.Action.C
        else:  # opponent's last move was D
            if random.random() < 0.05:  # 5% chance to defect
                return axelrod.Action.D
            else:
                return axelrod.Action.D
