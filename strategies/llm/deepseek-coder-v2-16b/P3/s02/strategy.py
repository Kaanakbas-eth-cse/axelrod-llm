import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not hasattr(self, 'history'):
            self.history = []
        if not hasattr(opponent, 'history'):
            opponent.history = []
        
        # Check for mistake in action
        if self._random.random() < 0.05:
            return axelrod.Action.C if self._random.random() < 0.5 else axelrod.Action.D
        
        # Calculate the probability of cooperation based on the opponent's history
        opponent_coop_count = sum(1 for action in opponent.history if action == axelrod.Action.C)
        opponent_defect_count = len(opponent.history) - opponent_coop_count
        
        # Calculate the average payoff for the opponent
        opponent_payoff = (opponent_coop_count * 3 + opponent_defect_count * 5) / len(opponent.history) if opponent.history else 0
        
        # Decide based on the calculated probability and the opponent's average payoff
        if opponent_payoff > 2:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
