import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent's history is empty, cooperate as the first move
        if not opponent.history:
            return axelrod.Action.C
        
        # Check the last action of the opponent
        if opponent.history[-1] == axelrod.Action.D:
            # If the opponent defected last turn, defect this turn
            return axelrod.Action.D
        else:
            # If the opponent cooperated last turn, cooperate this turn
            return axelrod.Action.C
