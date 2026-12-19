import axelrod
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.retaliation_count = 0
        self.retaliation_limit = 3
        self.cooperation_restored = False

    def strategy(self, opponent):
        if not self.history:
            # First move: always cooperate
            return axelrod.Action.C

        if self.cooperation_restored:
            self.cooperation_restored = False
            return axelrod.Action.C

        if opponent.history[-1] == axelrod.Action.D:
            if self.retaliation_count < self.retaliation_limit:
                self.retaliation_count += 1
                return axelrod.Action.D
            else:
                # Retaliation completed, try to restore cooperation
                self.retaliation_count = 0
                self.cooperation_restored = True
                return axelrod.Action.C
        else:
            # Opponent cooperated, continue to cooperate
            return axelrod.Action.C
