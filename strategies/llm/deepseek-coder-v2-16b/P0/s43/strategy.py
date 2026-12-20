import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent's history is empty, default to cooperate
        if not opponent.history:
            return axelrod.Action.C
        
        # If the opponent's history is not empty, check the last move
        if opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
