import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent has never played before, cooperate
        if not opponent.history:
            return axelrod.Action.C
        
        # Randomly introduce a small probability of defecting to avoid predictability
        if self._random.random() < 0.05:
            return axelrod.Action.D
        
        # Otherwise, play Tit for Tat: cooperate if the opponent's last move was cooperate, defect otherwise
        return opponent.history[-1]
