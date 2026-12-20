from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM Strategy"
    version = "1.0"

    def strategy(self, opponent):
        # Cooperate for the first 100 rounds, then switch to defecting if average score is low
        def average_score(history):
            return sum(1 if action == Action.C else 0 for action in history[-100:]) / 100

        my_average = average_score(self.history)
        opponent_average = average_score(opponent.history)

        if my_average < opponent_average and my_average < 60:  # if I'm losing, start defecting
            return Action.D
        else:  # otherwise, cooperate
            return Action.C
