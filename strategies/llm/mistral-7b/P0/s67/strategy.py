from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        # Define a function to calculate the probability of cooperation
        def p_cooperate(history):
            # Count the number of mutual cooperations and defects
            cooperation, defection = 0, 0
            for action in history:
                if action == Action.C:
                    cooperation += 1
                elif action == Action.D:
                    defection += 1

            # Calculate the proportion of cooperative actions in the history
            proportion = cooperation / (cooperation + defection + 1)

            # Apply the learned probability from the title of the question
            return max(0.2, 1 - proportion)

        # Get the histories of past actions for both player and opponent
        my_history, opponent_history = self.history, opponent.history

        # Calculate the probability of cooperation based on the histories
        p_cooperate_self = p_cooperate(my_history)
        p_cooperate_opponent = p_cooperate(opponent_history)

        # If both players have a high probability of cooperation, cooperate
        if p_cooperate_self > 0.5 and p_cooperate_opponent > 0.5:
            return Action.C

        # Otherwise, defect to maximize the payoff
        return Action.D
