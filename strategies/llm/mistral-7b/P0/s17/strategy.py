from axelrod import Player, Action
import math, random, copy

class LLMStrategy(Player):

    def __init__(self, id, name='LLMStrategy', version=('1.0.0', 'dev')):
        Player.__init__(self, id, name, version)

    def strategy(self, opponent):
        self_history = self.history[-100:]
        opp_history = opponent.history[-100:]

        cooperate_count = sum(action == Action.C for action in self_history)
        opp_cooperate_count = sum(action == Action.C for action in opp_history)

        if cooperate_count >= 80:
            return Action.C

        if len(self_history) > 100 and (cooperate_count + opp_cooperate_count) < 50:
            return Action.D

        random_choice = math.floor(self._random.random() * 2)
        return Action(random_choice)
