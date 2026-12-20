import axelrod
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.rounds_defected = 0

    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C
        
        if opponent.history[-1] == axelrod.Action.D:
            self.rounds_defected += 1
            if self.rounds_defected < 3:
                return axelrod.Action.D
            else:
                self.rounds_defected = 0
                if self._random.random() < 0.1:  # 10% chance to defect randomly
                    return axelrod.Action.D
                else:
                    return axelrod.Action.C
        else:
            self.rounds_defected = 0
            return axelrod.Action.C
