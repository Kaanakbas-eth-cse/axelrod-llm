import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # Calculate the probability of defecting based on opponent's past actions
        cooperate_count = sum(1 for action in opponent.history if action == ax.Action.C)
        defect_count = len(opponent.history) - cooperate_count
        
        # Calculate the probability of defecting based on random chance
        random_defect_prob = 0.05 * len(opponent.history)
        
        # Combine the two probabilities
        total_prob = cooperate_count / len(opponent.history) if len(opponent.history) > 0 else 0
        total_prob = max(0.01, min(0.99, total_prob))
        defect_prob = max(0.01, min(0.99, total_prob + random_defect_prob))
        
        # Flip a coin to determine action
        flip = self._random.random() < defect_prob
        
        # Choose to cooperate if the probability of defecting is low, otherwise defect
        return ax.Action.C if not flip else ax.Action.D
