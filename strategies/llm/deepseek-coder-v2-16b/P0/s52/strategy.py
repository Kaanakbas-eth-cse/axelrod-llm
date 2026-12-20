import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Cooperate on the first move
        last_opponent_move = opponent.history[-1]
        if random.random() < 0.1:  # 10% chance to defect
            return axelrod.Action.D
        if last_opponent_move == axelrod.Action.C:
            return axelrod.Action.C  # Cooperate if opponent cooperates
        else:
            return axelrod.Action.D  # Defect if opponent defects
