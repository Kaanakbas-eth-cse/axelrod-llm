import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent's history is empty, cooperate to start
        if not opponent.history:
            return axelrod.Action.C
        
        # If the opponent's history is not empty, look at the last action
        opponent_last_action = opponent.history[-1]
        
        # If the opponent cooperated last round, cooperate
        if opponent_last_action == axelrod.Action.C:
            return axelrod.Action.C
        # If the opponent defected last round, defect
        else:
            return axelrod.Action.D
