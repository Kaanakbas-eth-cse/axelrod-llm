import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Cooperate on the first move
        opponent_last_move = opponent.history[-1]
        if opponent_last_move == axelrod.Action.C:
            if random.random() < 0.9:  # 90% chance to cooperate
                return axelrod.Action.C
            else:
                return axelrod.Action.D  # 10% chance to defect
        else:
            if random.random() < 0.8:  # 80% chance to defect
                return axelrod.Action.D
            else:
                return axelrod.Action.C  # 20% chance to cooperate
