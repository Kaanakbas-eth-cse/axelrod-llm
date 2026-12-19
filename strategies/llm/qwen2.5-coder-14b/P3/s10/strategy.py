import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Start by cooperating
        if len(self.history) == 0:
            return axelrod.Action.C
        
        # Count the number of cooperations and defections by the opponent
        opponent_cooperations = opponent.history.count(axelrod.Action.C)
        opponent_defections = opponent.history.count(axelrod.Action.D)
        
        # If opponent has defected more than cooperated, defect with probability 0.7
        if opponent_defections > opponent_cooperations:
            if self._random.random() < 0.7:
                return axelrod.Action.D
        
        # Otherwise, cooperate
        return axelrod.Action.C
