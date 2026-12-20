from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):
    name = "LLM Strategy"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))
        your_previous_actions = self.history[-history_length:]
        opponent_previous_actions = opponent.history[-history_length:]

        my_defect_count = sum(action == Action.D for action in your_previous_actions)
        opponent_defect_count = sum(action == Action.D for action in opponent_previous_actions)

        # Cooperate if both players have defected less than a third of the time
        if my_defect_count < history_length // 3 and opponent_defect_count < history_length // 3:
            return Action.C
        else:
            # Defect otherwise
            return Action.D
