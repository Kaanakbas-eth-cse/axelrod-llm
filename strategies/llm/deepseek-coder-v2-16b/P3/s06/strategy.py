import axelrod
import random
import math

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not hasattr(self, 'history'):
            self.history = []
        if len(self.history) == 0:
            return axelrod.Action.C  # Cooperate on the first move
        if opponent.history[-1] == axelrod.Action.C:
            if random.random() < 0.95:  # 95% chance to cooperate
                return axelrod.Action.C
            else:
                return axelrod.Action.D  # 5% chance to defect
        else:
            return axelrod.Action.D  # Defect on the next move if opponent defected last
