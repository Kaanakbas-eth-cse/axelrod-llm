import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not hasattr(self, 'history'):
            self.history = []
        
        if len(self.history) == 0:
            return axelrod.Action.C
        
        # Check if opponent's history is available
        if not hasattr(opponent, 'history'):
            return axelrod.Action.D
        
        # Implement a simple tit-for-tat strategy
        if len(opponent.history) == 0:
            return axelrod.Action.C
        
        last_opponent_move = opponent.history[-1]
        if last_opponent_move == axelrod.Action.C:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
