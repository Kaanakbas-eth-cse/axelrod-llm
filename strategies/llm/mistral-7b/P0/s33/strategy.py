from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    def strategy(self, opponent):
        # The LLMStrategy defects if the opponent has defected more than 60% of the time,
        # otherwise it cooperates. This strategy is called "Lovasz Local Lemma" and is used in computer science.

        total_rounds = len(self.history) + len(opponent.history)
        self_defects = self.history.count(Action.D)
        opponent_defects = opponent.history.count(Action.D)

        if total_rounds == 0:
            return Action.C

        self_defect_rate = self_defects / total_rounds
        opponent_defect_rate = opponent_defects / total_rounds

        if self_defect_rate > 0.6 or opponent_defect_rate > 0.6:
            return Action.D
        else:
            return Action.C
