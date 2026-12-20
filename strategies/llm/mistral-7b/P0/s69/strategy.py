from axelrod import Player, Action
import random

class LLMStrategy(Player):

    def __init__(self, identifier=None, name='LLMStrategy', **kwargs):
        super().__init__(identifier=identifier, name=name, **kwargs)

    def strategy(self, opponent):
        number_of_rounds = getattr(self, 'number_of_rounds', None)
        if number_of_rounds is None:
            self.number_of_rounds = len(self.history) // 200

        if self._random.random() > 0.5 and number_of_rounds > 1:
            return Action.D
        elif self._random.random() < 0.2:
            return Action.C
        else:
            return self.opponent_history_length(opponent) > self.history_length() and Action.C or Action.D
