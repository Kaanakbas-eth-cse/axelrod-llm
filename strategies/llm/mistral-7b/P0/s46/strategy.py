from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):
    """LLM Strategy for the Prisoner's Dilemma game"""

    name = "LLM Strategy"
    version = "1.0"

    def strategy(self, opponent):
        """Decide on action based on the past actions of the opponent"""

        # Keep track of the frequency of opponent's actions
        cooperate_opponent = self.history[-20:].count(Action.C)
        defect_opponent = self.history[-20:].count(Action.D)

        # Adjust for a more cooperative approach in the beginning
        if len(self.history) < 20:
            cooperate_opponent *= len(self.history) / 20
            defect_opponent *= len(self.history) / 20

        # Use the LLM coefficient to determine the action
        if cooperate_opponent > defect_opponent:
            action = Action.C
        else:
            action = Action.D

        # Randomly deviate from the strategy with a small probability
        if self._random.random() < 0.05:
            action = Action.opposite(action)

        return action
