from axelrod import Player, Action
import random

class LLMStrategy(Player):
    """
    A simple LLM strategy that cooperates with high probability in the Prisoner's Dilemma game.
    """

    def __init__(self, identifier=None, name='LLM', version='1.0'):
        super().__init__(identifier, name, version)

    def strategy(self, opponent):
        """
        Decides on an action to take, given the current opponent.
        """
        cooperation_probability = 0.8  # probability of cooperating
        history_length = len(self.history) + len(opponent.history)  # combined history length

        # Cooperate with high probability and defect otherwise
        return Action.C if self._random.random() < cooperation_probability \
            or history_length > 200 \
            or (len(self.history) > 10 and self.history[-2] == Action.C and opponent.history[-2] == Action.C) \
            else Action.D
