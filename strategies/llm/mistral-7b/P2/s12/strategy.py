from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):

    name = "LLMStrategy"
    description = "A strategy that values mutual cooperation. It adapts its cooperative behavior based on the opponent's responses."

    def strategy(self, opponent):
        self_cooperative = 0.5  # initial cooperative probability
        opp_cooperative = self._random.randrange(0, 10) / 10  # initial estimate of opponent's cooperative probability
        history_length = 100  # consider past 100 actions for decision-making

        for action in opponent.history[-history_length:-1]:
            if action == Action.D:
                opp_cooperative += 0.01
            elif action == Action.C:
                opp_cooperative -= 0.01

        if self_cooperative > 0.9:  # if very cooperative, be less cooperative to avoid exploitation
            self_cooperative -= 0.01

        if self_cooperative < 0.1 and opp_cooperative > 0.7:  # if very uncooperative opponent, be more cooperative
            self_cooperative += 0.01

        if self._random.random() < self_cooperative:
            return Action.C
        else:
            return Action.D
