import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If we're just starting out, mirror our opponent's first move
        if len(opponent.history) == 0:
            return axelrod.Action.C  # Initial cooperative move
        else:
            # If opponent defected in the last round, defect too
            if opponent.history[-1] == axelrod.Action.D:
                return axelrod.Action.D
            # If we defected in the last round but opponent cooperated, 
            # cooperate this time to avoid escalating the conflict
            elif self.history[-1] == axelrod.Action.D:
                return axelrod.Action.C
            # If both cooperated in the last round, do the same
            elif self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.C
            # With a 50% chance, switch to cooperative or defecting behavior
            else:
                if self._random.random() < 0.5:
                    return axelrod.Action.C
                else:
                    return axelrod.Action.D
