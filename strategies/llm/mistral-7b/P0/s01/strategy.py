from axelrod import Player, Action
import random, math

class LLMStrategy(Player):

    def __init__(self, _id, name='LLM', version='1.0'):
        super().__init__(_id, name, version)

    def strategy(self, opponent):
        my_history = self.history[-100:]
        opponent_history = opponent.history[-100:]

        # Count number of previous cooperative actions
        self_coop = sum(action == Action.C for action in my_history)
        opponent_coop = sum(action == Action.C for action in opponent_history)

        # Cooperate when opponent has cooperated more than 60% of the time
        if opponent_coop > (len(opponent_history) * 0.6):
            return Action.C

        # Otherwise, use random action
        if self._random.random() < 0.2:
            return Action.C
        else:
            return Action.D
