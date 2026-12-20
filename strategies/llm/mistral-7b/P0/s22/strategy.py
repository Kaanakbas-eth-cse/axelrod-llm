from axelrod import Player, Action
import math, random

class LLMStrategy(Player):
    name = "LLM Strategy"

    def strategy(self, opponent):
        cooperation_threshold = 0.8

        # Calculate average cooperation rate of self and opponent
        self_cooperation_rate = len(self.history) > 0 and \
            self.history[-1] == Action.C and \
            (sum([action == Action.C for action in self.history[:-1]]) + 1) / len(self.history[:-1])

        opponent_cooperation_rate = len(opponent.history) > 0 and \
            opponent.history[-1] == Action.C and \
            (sum([action == Action.C for action in opponent.history[:-1]]) + 1) / len(opponent.history[:-1])

        # Decide action based on cooperation rates
        if self_cooperation_rate > cooperation_threshold and opponent_cooperation_rate > cooperation_threshold:
            return Action.C
        elif self_cooperation_rate > cooperation_threshold:
            return Action.D
        elif opponent_cooperation_rate > cooperation_threshold:
            return Action.C
        else:
            return Action.D
