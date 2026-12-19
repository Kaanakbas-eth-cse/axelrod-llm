import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Start by cooperating
        if not self.history:
            return axelrod.Action.C
        
        # Determine the opponent's last action, accounting for possible errors
        last_action = opponent.history[-1]
        if self._random.random() < 0.05:
            last_action = axelrod.Action.D if last_action == axelrod.Action.C else axelrod.Action.C
        
        # Simple Tit for Tat strategy with error correction
        if last_action == axelrod.Action.C:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
