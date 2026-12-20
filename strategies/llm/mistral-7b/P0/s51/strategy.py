from axelrod import Player, Action
import math, random, time

class LLMStrategy(Player):

    def __init__(self, identifier=None, name='LLMStrategy', version='1.0'):
        super().__init__(identifier, name, version)
        self.turns_played = 0

    def strategy(self, opponent):
        self.turns_played += 1
        cooperation_threshold = 75  # Adjustable cooperation percentage
        if self.turns_played < 200:
            if random.uniform(0, 100) < cooperation_threshold:
                return Action.C
            else:
                return Action.D
        else:
            avg_cooperation = sum(self.history[-200:]) / 200
            if avg_cooperation > cooperation_threshold:
                return Action.C
            else:
                return Action.D
