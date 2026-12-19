import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent's history is empty, cooperate
        if not opponent.history:
            return axelrod.Action.C
        
        # If the opponent has defected in the past, cooperate with a probability based on the opponent's defect count
        defect_count = sum(1 for action in opponent.history if action == axelrod.Action.D)
        if defect_count > 0:
            if self._random.random() < 0.1 * (defect_count / len(opponent.history)):
                return axelrod.Action.D
        
        # Otherwise, cooperate
        return axelrod.Action.C
