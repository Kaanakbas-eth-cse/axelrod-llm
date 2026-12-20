from axelrod import Player, Action
import random

class LLMStrategy(Player):
    name = "LLMStrategyCorrected"

    def strategy(self, opponent):
        if not self.history or len(self.history) < 2:
            return Action.C

        # Calculate the frequency of cooperate (C) and defect (D) actions by self and opponent
        self_c = sum([action == Action.C for round_ in self.history if round_ is not None])/len(self.history)
        opponent_c = sum([action == Action.C for round_ in opponent.history if round_ is not None])/len(opponent.history)

        # If both players have cooperated more than 50% of the time, cooperate
        if self_c > 0.5 and opponent_c > 0.5:
            return Action.C
        # Otherwise, defect
        return Action.D
