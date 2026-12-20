from axelrod import Player, Action
import random, math

class LLMStrategy(Player):

    name = "RandomCooperater"
    version = (1, "Initial Release")

    def strategy(self, opponent):
        return Action.C if random.random() < 0.8 else Action.D
