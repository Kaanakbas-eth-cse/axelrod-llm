import axelrod
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.coop_streak = 0
        self.defect_streak = 0

    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C

        # Calculate the probabilities based on streaks
        if self.coop_streak > 0:
            p_coop = 0.8
        else:
            p_coop = 0.2

        if self.defect_streak > 0:
            p_defect = 0.8
        else:
            p_defect = 0.2

        # Determine the next action
        if self._random.random() < p_coop:
            next_move = axelrod.Action.C
        else:
            next_move = axelrod.Action.D

        # Update streaks
        if next_move == axelrod.Action.C and opponent.history[-1] == axelrod.Action.C:
            self.coop_streak += 1
            self.defect_streak = 0
        elif next_move == axelrod.Action.D and opponent.history[-1] == axelrod.Action.D:
            self.defect_streak += 1
            self.coop_streak = 0
        else:
            self.coop_streak = 0
            self.defect_streak = 0

        return next_move
