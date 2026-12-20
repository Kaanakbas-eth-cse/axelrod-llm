from axelrod import Player, Action
import random

class LLMStrategy(Player):

    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        history = self.history + opponent.history
        if len(history) > 0:
            flip = random.uniform(0, 1)
            if flip < 0.05:
                history[-1] = 'D' if type(history[-1]) is int else history[-1]['action'] = 'D'

        actions = {'CC': 9, 'CD': 4, 'DC': 6, 'DD': 1, 'C': 3, 'D': 5}[(history[-2:] if len(history) > 1 else (history[-1], Action.C)) + (history[-1], )]
        return Action.C if actions > 5 else Action.D
