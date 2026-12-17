import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent defected in the last round, defect
        if opponent.history and opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        
        # If the opponent cooperated in the last round, cooperate
        if opponent.history and opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        
        # If this is the first round, cooperate
        return axelrod.Action.C
