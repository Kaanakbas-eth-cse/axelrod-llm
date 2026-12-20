from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    def strategy(self, opponent):
        # This strategy uses tit-for-tat with a small probability of deviation
        # to mimic unpredictability and prevent opponents from exploiting a pattern
        history_length = min(len(self.history), len(opponent.history))
        if history_length < 2:
            # Randomly defect with a small probability at the beginning
            return Action.D if self._random.random() < 0.1 else Action.C

        # Cooperate if the opponent has cooperated in the past,
        # defect if the opponent has defected in the past,
        # and defect with a small probability even if the opponent has cooperated
        my_last_action = self.history[-1] if self.history else None
        opp_last_action = opponent.history[-1] if opponent.history else None
        if (my_last_action == Action.C and opp_last_action == Action.C) or \
           (my_last_action == Action.D and opp_last_action == Action.D):
            # If the opponent has cooperated in the past, cooperate with a probability of 0.9
            cooperate_prob = 0.9 if opp_last_action == Action.C else 0.1
            return Action.D if self._random.random() < cooperate_prob else Action.C
        else:
            # Otherwise, defect
            return Action.D
