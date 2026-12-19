from axelrod import Player, Action
import random, math

class LLMStrategy(Player):

    def __init__(self, identifier=None, name='LLMStrategy'):
        super().__init__(identifier=identifier, name=name)

    def strategy(self, opponent):
        history = self.history + opponent.history
        total_actions = len(history)
        cooperation_count = sum(1 for action in history if action == Action.C)

        # Cooperate with a probability proportional to the number of cooperative actions
        cooperate_prob = cooperation_count / total_actions

        # Randomly flip the action with a probability of 0.05
        flip_prob = 0.05

        # Determine the action to take based on the probabilities
        if self._random.random() < cooperate_prob + (1 - cooperate_prob) * (1 - self._random.random())**(1/flip_prob):
            return Action.C
        else:
            return Action.D
