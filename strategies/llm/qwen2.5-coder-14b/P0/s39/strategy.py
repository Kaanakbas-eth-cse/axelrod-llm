import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            # Start with cooperation
            return axelrod.Action.C
        
        # Calculate the opponent's cooperation rate
        coop_rate = opponent.history.count(axelrod.Action.C) / len(opponent.history)
        
        # Decide action based on cooperation rate and a random factor
        if coop_rate > 0.5 or self._random.random() > 0.3:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
