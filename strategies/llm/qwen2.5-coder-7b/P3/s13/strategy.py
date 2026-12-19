import axelrod
import random

class LLMStrategy(axelrod.Player):
    name = "LLMStrategy"
    
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Start with cooperation
        
        # Get the last action of both players
        last_action_self = self.history[-1]
        last_action_opponent = opponent.history[-1]
        
        # Calculate the probability of defecting based on the opponent's last action
        if last_action_opponent == axelrod.Action.C:
            defect_probability = 0.1
        else:
            defect_probability = 0.9
        
        # Randomly decide to flip the action with a small probability
        if self._random.random() < 0.05:
            return axelrod.Action.C if last_action_self == axelrod.Action.D else axelrod.Action.D
        
        # Decide the next action based on the calculated probability
        if self._random.random() < defect_probability:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
