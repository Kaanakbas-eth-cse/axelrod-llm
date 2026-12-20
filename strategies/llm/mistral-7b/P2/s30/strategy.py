from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):
    name = "Nice Tit-for-Tat"
    version = "1.0"

    def strategy(self, opponent):
        history = self.history + opponent.history
        if len(history) < 2:
            return Action.C
        else:
            last_two = history[-2:]
            if last_two[0] == last_two[1] == Action.C:
                return Action.C
            elif last_two[0] == Action.C and last_two[1] == Action.D:
                return Action.D
            elif last_two[0] == Action.D and last_two[1] == Action.C:
                return Action.C
            else:
                return Action.D
