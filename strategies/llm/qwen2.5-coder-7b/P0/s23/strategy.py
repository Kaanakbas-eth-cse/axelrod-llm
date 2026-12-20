import axelrod as axl
import random

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        # Tit-for-Tat with a small probability of random deviation
        if not self.history:
            return axl.Action.C  # First move is always cooperate
        else:
            last_opponent_move = opponent.history[-1]
            if last_opponent_move == axl.Action.D:
                return axl.Action.D  # Defect if opponent defects
            else:
                # 5% chance to defect randomly
                if self._random.random() < 0.05:
                    return axl.Action.D
                else:
                    return axl.Action.C  # Otherwise, cooperate
