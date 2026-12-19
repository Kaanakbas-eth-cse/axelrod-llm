from axelrod import Player, Action, History
import math
import random

class LLMStrategy(Player):

    name = "LLM Corrected"

    def strategy(self, opponent):
        self_actions = [action for action in self.history if action == Action.C or action == Action.D]
        opp_actions = [action for action in opponent.history if action == Action.C or action == Action.D]

        n_rounds = len(self_actions)
        if n_rounds == 0:
            return Action.C

        my_defects = self_actions.count(Action.D)
        opp_cooperates = opp_actions.count(Action.C)

        payoff_matrix = {
            (Action.C, Action.C): (3, 3),
            (Action.C, Action.D): (0, 5),
            (Action.D, Action.C): (5, 0),
            (Action.D, Action.D): (1, 1),
        }

        chosen_action = Action.C
        for action1, payoffs1 in payoff_matrix.items():
            for action2, payoffs2 in payoff_matrix.items():
                if len(self_actions) == len(opp_actions) and my_defects + opp_cooperates == n_rounds - 1:
                    if my_defects == n_rounds - 1 or opp_cooperates == n_rounds - 1:
                        continue
                    if (action1[0], action2[0]) != (Action.D, Action.D) and payoffs1[1] >= payoffs2[1]:
                        chosen_action = action1[0]
                if len(self_actions) > len(opp_actions) and opp_cooperates >= my_defects:
                    if (action1[0], action2[0]) != (Action.D, Action.D) and payoffs1[0] >= payoffs2[0]:
                        chosen_action = action1[0]
        return chosen_action
