from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):

    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))
        if history_length == 0:
            return Action.C

        cooperative_moves = sum([action == Action.C for action in self.history[-history_length:]])
        opponent_cooperative_moves = sum([action == Action.C for action in opponent.history[-history_length:]])

        self_cooperation_rate = cooperative_moves / history_length if history_length > 0 else 0
        opponent_cooperation_rate = opponent_cooperative_moves / history_length if history_length > 0 else 0

        cooperation_threshold = 0.7

        if self_cooperation_rate > cooperation_threshold:
            if opponent_cooperation_rate > cooperation_threshold:
                # Both cooperative players cooperate
                return Action.C
            else:
                # Defect to punish the non-cooperative opponent
                return Action.D
        else:
            # Defect to avoid being consistently exploited
            if random.uniform(0, 1) < (1 - cooperation_threshold) ** 2:
                return Action.D
            else:
                # Cooperate to maintain a chance of cooperation
                return Action.C
