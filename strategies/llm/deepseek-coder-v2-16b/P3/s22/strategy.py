import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Initialize the probability of cooperating based on the opponent's history
        if not hasattr(self, 'prob_cooperate'):
            self.prob_cooperate = 0.5
        
        # Update the probability based on the opponent's history
        if len(opponent.history) > 0:
            if 'D' in opponent.history[-1]:
                self.prob_cooperate = max(0.05, self.prob_cooperate - 0.1)
            else:
                self.prob_cooperate = min(0.95, self.prob_cooperate + 0.1)
        
        # Flip a coin with a 95% chance to cooperate and 5% chance to defect
        if self._random.random() < self.prob_cooperate:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
