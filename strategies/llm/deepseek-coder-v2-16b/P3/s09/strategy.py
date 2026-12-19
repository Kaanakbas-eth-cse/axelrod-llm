import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Tit For Tat with a small probability of defecting
        if random.random() < 0.9:  # 90% of the time, follow Tit For Tat
            if len(opponent.history) == 0:  # Cooperate on the first move
                return axelrod.Action.C
            else:
                if opponent.history[-1] == axelrod.Action.C:
                    return axelrod.Action.C
                else:
                    return axelrod.Action.D
        else:  # 10% of the time, defect
            return axelrod.Action.D
