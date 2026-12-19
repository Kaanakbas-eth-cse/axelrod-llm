from axelrod import Player, Action
import math, random, statistics

class LLMStrategy(Player):

    name = "LLM Corrected"
    version = "1.0"

    def strategy(self, opponent):
        history_mean = statistics.mean([a for a, _ in zip(self.history, opponent.history) if a == Action.C])
        action = Action.C if history_mean > 0.5 else Action.D
        return action
