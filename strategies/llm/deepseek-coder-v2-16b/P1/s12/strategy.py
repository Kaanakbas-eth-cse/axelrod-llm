import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If this is the first round, cooperate
        if not self.history:
            return axelrod.Action.C
        
        # If the opponent has a history of cooperating, cooperate
        if opponent.defections == 0:
            return axelrod.Action.C
        
        # If the opponent has defected in the past, defect
        return axelrod.Action.D
