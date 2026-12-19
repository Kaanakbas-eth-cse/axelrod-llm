import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Start by cooperating
        if not self.history:
            return axelrod.Action.C
        
        # Check if the opponent cooperated in the last round
        last_opponent_action = opponent.history[-1]
        
        # If the opponent defected, defect with a probability of 0.1
        if last_opponent_action == axelrod.Action.D:
            if self._random.random() < 0.1:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        
        # Otherwise, cooperate
        return axelrod.Action.C
