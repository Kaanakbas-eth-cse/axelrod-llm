import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Initialize the history of actions for both players
        if not hasattr(self, 'history'):
            self.history = []
        
        # If it's the first round, cooperate
        if len(self.history) == 0:
            return axelrod.Action.C
        
        # If it's the second round and the opponent defected, defect to initiate tit-for-tat
        if len(self.history) == 1 and opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        
        # If it's the third round and the opponent defected in the first round, defect to initiate tit-for-tat
        if len(self.history) == 2 and opponent.history[0] == axelrod.Action.D:
            return axelrod.Action.D
        
        # Tit-for-tat strategy
        if len(opponent.history) > 0:
            last_move_opponent = opponent.history[-1]
            if last_move_opponent == axelrod.Action.C:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        
        # Default to cooperate if no specific condition is met
        return axelrod.Action.C
