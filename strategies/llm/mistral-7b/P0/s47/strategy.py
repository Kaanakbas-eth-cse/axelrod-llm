from axelrod import Player, Action
import random

class LLMStrategy(Player):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def strategy(self, opponent):
        # Choose to cooperate 30% of the time, defect otherwise
        prob_cooperate = 0.3
        if random.random() < prob_cooperate:
            return Action.C
        else:
            return Action.D
