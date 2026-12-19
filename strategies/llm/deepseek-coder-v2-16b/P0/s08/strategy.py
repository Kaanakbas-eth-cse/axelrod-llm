import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent has not made any moves, cooperate
        if not opponent.history:
            return axelrod.Action.C
        
        # If the opponent has defected in the last 10 rounds, defect
        if opponent.history[-10:].count(axelrod.Action.D) > 5:
            return axelrod.Action.D
        
        # Otherwise, cooperate
        return axelrod.Action.C
