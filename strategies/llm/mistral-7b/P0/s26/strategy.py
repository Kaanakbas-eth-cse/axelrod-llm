from axelrod import Player, Action
import random, math

class LLMStrategy(Player):
    name = "LLMStrategyCorrected"
    version = "1.0"

    def strategy(self, opponent):
        # Check past actions of both players
        my_history = self.history[-50:]
        opponent_history = opponent.history[-50:]

        # Calculate the percentage of cooperate actions in the past 50 rounds for both players
        my_coop_ratio = sum(1 for action in my_history if action == Action.C) / 50
        opponent_coop_ratio = sum(1 for action in opponent_history if action == Action.C) / 50

        # Decide the current action based on the past cooperate ratios
        if my_coop_ratio > 0.8 and opponent_coop_ratio > 0.8:
            # Both players have cooperated frequently in the past 50 rounds, so cooperate
            return Action.C
        elif my_coop_ratio > 0.8:
            # I have cooperated frequently in the past 50 rounds, but the opponent has not, so defect
            return Action.D
        elif opponent_coop_ratio > 0.8:
            # The opponent has cooperated frequently in the past 50 rounds, but I have not, so cooperate
            return Action.C
        else:
            # Neither player has cooperated frequently in the past 50 rounds, so randomize the decision
            if self._random.random() < 0.5:
                return Action.C
            else:
                return Action.D
