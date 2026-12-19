from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM"

    def strategy(self, opponent):
        self_wins, opp_wins = 0, 0

        for action in self.history[-200:]:
            if action == Action.C and opponent.history[-1] == Action.C:
                self_wins += 3
            elif action == Action.C and opponent.history[-1] == Action.D:
                opp_wins += 5
            elif action == Action.D and opponent.history[-1] == Action.C:
                opp_wins += 5
            elif action == Action.D and opponent.history[-1] == Action.D:
                self_wins += 1

        if self_wins > opp_wins:
            return Action.C
        elif self_wins < opp_wins:
            return Action.D
        else:
            return Action.C if self._random.random() > 0.5 else Action.D
