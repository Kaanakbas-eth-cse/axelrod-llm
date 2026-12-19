import axelrod
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.cooperation_threshold = 0.6
        self.defection_threshold = 0.4

    def strategy(self, opponent):
        if not opponent.history:
            # Start by cooperating
            return axelrod.Action.C

        # Calculate the proportion of the opponent's history that is cooperation
        cooperation_ratio = opponent.history.count(axelrod.Action.C) / len(opponent.history)
        defection_ratio = opponent.history.count(axelrod.Action.D) / len(opponent.history)

        # Randomness factor to introduce variation
        random_factor = self._random.random()

        if cooperation_ratio >= self.cooperation_threshold:
            # Opponent cooperates more than expected, so cooperate
            return axelrod.Action.C
        elif defection_ratio >= self.defection_threshold:
            # Opponent defects more than expected, so defect
            return axelrod.Action.D
        else:
            # Neutral case, decide based on random factor
            if random_factor < 0.5:
                return axelrod.Action.C
            else:
                return axelrod.Action.D

    def reset(self):
        super().reset()
        self.cooperation_threshold = 0.6
        self.defection_threshold = 0.4
