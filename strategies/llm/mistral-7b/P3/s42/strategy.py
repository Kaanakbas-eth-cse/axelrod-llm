from axelrod import Action, Player
import random
import math

class LLMStrategy(Player):
    name = "TitForTat"

    def strategy(self, opponent):
        self.history = self.history or []
        if not opponent.history:
            return Action.C

        my_last_action = self.history[-1] if self.history else None
        opp_last_action = opponent.history[-1]

        if my_last_action == Action.C and opp_last_action == Action.D:
            return Action.D
        elif my_last_action == Action.D and opp_last_action == Action.C:
            return Action.C
        else:
            return my_last_action
