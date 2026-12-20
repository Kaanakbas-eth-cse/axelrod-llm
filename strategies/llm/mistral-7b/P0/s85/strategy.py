from axelrod import Player, Action
import random, math

class LLMStrategy(Player):

    def __init__(self, id, name='LLM Strategy', version='1.0'):
        super().__init__(id, name, version)

    def strategy(self, opponent):
        return LLMStrategy._best_response(self.history, opponent.history)

    @staticmethod
    def _best_response(history, opp_history):
        if history == opp_history or len(history) < 5:
            return Action.C
        else:
            return Action.D
