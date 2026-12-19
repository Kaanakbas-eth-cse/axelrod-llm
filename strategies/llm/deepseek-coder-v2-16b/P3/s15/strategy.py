import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # TitForTat with a slight modification for exploration
        if not hasattr(self, 'history'):
            return axelrod.Action.C
        
        if random.random() < 0.05:  # 5% chance to make a mistake
            return axelrod.Action.D if self.history[-1] == axelrod.Action.C else axelrod.Action.C
        
        if len(opponent.history) == 0:
            return axelrod.Action.C
        
        if opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
