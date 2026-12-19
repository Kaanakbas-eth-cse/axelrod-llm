from axelrod import Player, Action
import math, random

class LLMStrategy(Player):
    name = "LLM Corrected"

    def strategy(self, opponent):
        self.history = list(filter(None, self.history))  # remove None values
        opponent_history = list(filter(None, opponent.history))

        # handle division by zero error
        if len(self.history) == 0 or len(opponent_history) == 0:
            return Action.C

        my_avg = sum(self.history[-100:]) / len(self.history[-100:])
        opp_avg = sum(opponent_history[-100:]) / len(opponent_history[-100:])

        if my_avg > 0.7 and opp_avg < 0.3:
            return Action.D
        elif my_avg < 0.3 and opp_avg > 0.7:
            return Action.C
        else:
            return Action(math.floor(random.uniform(0, 1)))  # randomly choose between C or D
