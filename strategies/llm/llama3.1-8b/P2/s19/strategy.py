import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.cooperations = 0

    def strategy(self, opponent):
        # Calculate the probability of mutual cooperation based on the length of histories and the most recent actions
        p = 1 / (1 + max(len(self.history), len(opponent.history)))
        
        # If this is the first few rounds, cooperate
        if len(self.history) <= 2:
            return axelrod.Action.C
        
        # If the other player has been cooperating recently, cooperate too
        if len(self.history) > 1 and opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        
        # If the opponent has been defecting recently, defect
        if len(opponent.history) > 1 and opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        
        # Cooperate with probability based on mutual cooperation history
        if len(self.history) > 1 and self.history[-1] == axelrod.Action.C:
            if random.random() < p:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        else:
            return axelrod.Action.C
