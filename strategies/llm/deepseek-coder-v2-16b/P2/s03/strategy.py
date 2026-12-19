import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent has not made any moves, cooperate
        if not opponent.history:
            return axelrod.Action.C
        
        # If opponent has cooperated in the past, continue cooperation
        if 'C' in opponent.history:
            return axelrod.Action.C
        
        # If opponent has defected in the past, defect
        return axelrod.Action.D
