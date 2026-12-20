import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) < 5 or len(opponent.history) < 5:
            return axelrod.Action.C
        recent_self_actions = self.history[-5:]
        recent_opponent_actions = opponent.history[-5:]
        
        # Check if the opponent has cooperated in the last 5 moves
        opponent_cooperative_count = sum(1 for action in recent_opponent_actions if action == axelrod.Action.C)
        
        # If the opponent cooperated, cooperate
        if opponent_cooperative_count >= 4:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
