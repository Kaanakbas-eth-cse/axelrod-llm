from axelrod import Player, Action
import random, math

class LLMStrategy(Player):
    name = "LLM Corrected"
    version = "0.1"

    def strategy(self, opponent):
        history = self.history + opponent.history
        past_defeats = sum(1 for a in history if a == Action.D and (history[-2] == Action.D or history[-1] == Action.D))

        if len(history) > 200:
            history = history[-200:]

        if past_defeats > len(history) * 0.7:
            return Action.D
        else:
            return Action.C
