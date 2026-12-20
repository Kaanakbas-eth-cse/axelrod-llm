from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLMStrategyCorrected"
    version = "1.0"

    def strategy(self, opponent):
        my_history = self.history[1:]  # exclude the initial action
        opp_history = opponent._history[1:]  # access opponent's history

        # Calculate the frequency of cooperate and defect in my history
        my_coop_freq = sum(1 for action in my_history if action == Action.C) / len(my_history)
        my_defect_freq = 1 - my_coop_freq

        # Calculate the frequency of cooperate and defect in opponent's history
        opp_coop_freq = sum(1 for action in opp_history if action == Action.C) / len(opp_history)
        opp_defect_freq = 1 - opp_coop_freq

        # Define the payoff table
        payoffs = {
            (Action.C, Action.C): (3, 3),
            (Action.C, Action.D): (0, 5),
            (Action.D, Action.C): (5, 0),
            (Action.D, Action.D): (1, 1)
        }

        # Determine the action based on the payoffs and frequencies
        if my_coop_freq > 0.6 and opp_defect_freq > 0.6:
            action = Action.D
        elif my_defect_freq > 0.6 and opp_coop_freq > 0.6:
            action = Action.C
        else:
            # Randomly decide between cooperate and defect when neither player has a clear advantage
            if self._random.random() < 0.5:
                action = Action.C
            else:
                action = Action.D

        return action
