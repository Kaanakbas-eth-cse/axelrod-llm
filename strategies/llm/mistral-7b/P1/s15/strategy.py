from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    def __init__(self, identifier=None, name='LLM Strategy'):
        super().__init__(identifier, name)

    def strategy(self, opponent):
        """Choose an action based on the history of actions"""
        if len(self.history) < 20:
            # Randomly cooperate or defect in the first 20 rounds
            return self.random_action()

        # Calculate cooperation ratio for both players
        my_coop_ratio = len([action for action in self.history if action == Action.C]) / len(self.history)
        opp_coop_ratio = len([action for action in opponent.history if action == Action.C]) / len(opponent.history)

        # Defect if opponent cooperated more than 60% of the time, cooperate otherwise
        if opp_coop_ratio > 0.6:
            return Action.D
        else:
            return Action.C

    def random_action(self):
        """Return a random action: C or D"""
        return Action(math.floor(self._random.random() * 2))
