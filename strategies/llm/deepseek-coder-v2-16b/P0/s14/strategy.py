import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If history is empty, randomly choose between cooperate and defect
        if not self.history:
            return axelrod.Action.C if self._random.random() < 0.5 else axelrod.Action.D
        
        # Count the frequency of opponent's actions
        cooperate_count = sum(1 for action in opponent.history if action == axelrod.Action.C)
        defect_count = len(opponent.history) - cooperate_count
        
        # Predict opponent's next action based on past behavior
        # If opponent has cooperated more often, predict cooperate; otherwise, defect
        if cooperate_count > defect_count:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
