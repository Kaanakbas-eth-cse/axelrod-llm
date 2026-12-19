from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history), 200)

        my_cooperative_games = sum(1 for move in self.history[-history_length:] if move == Action.C)
        opponent_cooperative_games = sum(1 for move in opponent.history[-history_length:] if move == Action.C)

        # Cooperate if opponent has cooperated more than 60% of the time, otherwise defect
        if opponent_cooperative_games > math.floor(history_length * 0.6):
            return Action.C
        else:
            return Action.D
