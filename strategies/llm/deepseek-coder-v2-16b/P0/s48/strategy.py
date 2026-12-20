import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not hasattr(self, 'history'):
            self.history = []
        if not hasattr(opponent, 'history'):
            opponent.history = []
        
        # If the opponent has a history, we can use it to make a decision
        if opponent.history:
            # Count the number of times the opponent has cooperated and defected
            opponent_coop_count = sum(1 for action in opponent.history if action == axelrod.Action.C)
            opponent_defect_count = len(opponent.history) - opponent_coop_count

            # If the opponent has cooperated more than defected in the past, cooperate
            if opponent_coop_count >= opponent_defect_count:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        else:
            # If the opponent has no history, we have to cooperate to start
            return axelrod.Action.C
