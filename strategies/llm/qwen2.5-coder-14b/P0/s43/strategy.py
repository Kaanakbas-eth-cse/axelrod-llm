import axelrod
import random

class LLMStrategy(axelrod.Player):
    name = "LLMStrategy"
    
    def strategy(self, opponent):
        # Start by cooperating
        if not opponent.history:
            return axelrod.Action.C
        
        # Check for cycles or repetitive patterns
        if len(opponent.history) >= 10:
            last_10_moves = opponent.history[-10:]
            if all(move == last_10_moves[0] for move in last_10_moves):
                # If opponent repeats the same move, defect
                return axelrod.Action.D
        
        # Tit for Tat with a random factor
        if opponent.history[-1] == axelrod.Action.D:
            if self._random.random() < 0.8:  # 80% chance to defect
                return axelrod.Action.D
            else:  # 20% chance to cooperate
                return axelrod.Action.C
        else:
            return axelrod.Action.C
