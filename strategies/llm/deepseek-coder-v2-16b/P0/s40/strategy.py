import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If this is the first round, cooperate
        if not self.history:
            return axelrod.Action.C
        
        # If the opponent has a history, check if they defected in the last round
        if opponent.history:
            if opponent.history[-1] == axelrod.Action.D:
                # If the opponent defected, defect in the next round
                return axelrod.Action.D
        
        # Otherwise, cooperate
        return axelrod.Action.C
