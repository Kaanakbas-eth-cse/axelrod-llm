from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM Strategy"
    version = "1.0"

    def strategy(self, opponent):
        # Cooperate in the first round, then adjust cooperation based on opponent's behavior
        if len(self.history) < 1:
            return Action.C

        # Calculate the proportion of times the opponent has cooperated
        cooperated_opponent = len([action for action in opponent.history if action == Action.C]) / len(opponent.history)

        # Adjust cooperation based on the opponent's behavior
        if cooperated_opponent > 0.6:
            # Cooperate if the opponent cooperates more than 60% of the time
            return Action.C
        elif cooperated_opponent > 0.4:
            # Defect if the opponent cooperates between 40% and 60% of the time
            return Action.D if self._random.random() < 0.6 else Action.C
        else:
            # Always defect if the opponent cooperates less than 40% of the time
            return Action.D
