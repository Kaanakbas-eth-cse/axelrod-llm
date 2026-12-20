import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Define the threshold for cooperation based on the opponent's history
        cooperate_threshold = 0.5  # This is a simple heuristic, you can adjust this

        # Check the last action of the opponent to determine the threshold
        if len(opponent.history) > 0:
            last_action = opponent.history[-1]
            if last_action == axelrod.Action.C:
                cooperate_threshold += 0.05  # Increase the threshold slightly for cooperating opponents
            else:
                cooperate_threshold -= 0.05  # Decrease the threshold slightly for defecting opponents

        # Randomly flip the action with a 5% chance
        if self._random.random() < 0.05:
            return axelrod.Action.C if self._random.random() < 0.5 else axelrod.Action.D

        # Make the decision based on the threshold
        if self._random.random() < cooperate_threshold:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
