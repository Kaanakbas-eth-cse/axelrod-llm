from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        # Cooperate if the majority of past actions were cooperative, otherwise defect
        cooperative_actions = sum([action == Action.C for action in self.history[-100:]])
        opponent_cooperative_actions = sum([action == Action.C for action in opponent.history[-100:]])

        if cooperative_actions > opponent_cooperative_actions:
            return Action.C
        elif opponent_cooperative_actions > cooperative_actions:
            return Action.D
        else:
            # If both players have an equal number of cooperative actions, defect to promote cooperation in future rounds
            return Action.D
