import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axelrod.Action.C
        
        # Calculate the probability of the opponent's last action being flipped
        flip_prob = 0.05
        effective_opponent_last = opponent.history[-1] if self._random.random() > flip_prob else opponent.history[-1].flip()
        
        # Decide strategy based on effective opponent's last action
        if effective_opponent_last == axelrod.Action.C:
            return axelrod.Action.C
        else:
            # Simple retaliation strategy with a 10% chance to cooperate randomly
            if self._random.random() < 0.1:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
