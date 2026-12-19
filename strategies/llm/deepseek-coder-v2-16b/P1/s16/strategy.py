import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent's history is empty, cooperate (initial cooperation)
        if not opponent.history:
            return axelrod.Action.C
        
        # Check if the opponent has defected in the previous round
        if axelrod.Action.D in opponent.history:
            # If the opponent has defected before, consider defecting with a probability
            if self._random.random() < 0.3:  # 30% chance to defect
                return axelrod.Action.D
        
        # Otherwise, cooperate
        return axelrod.Action.C
