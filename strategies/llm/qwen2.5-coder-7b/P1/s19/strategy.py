import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    name = "LLM Strategy"
    
    def __init__(self):
        super().__init__()
        self.last_opponent_action = axl.Action.C  # Initialize with Cooperate
        self.deviation_probability = 0.1  # Probability of deviating from Tit-for-Tat

    def strategy(self, opponent):
        if self._random.random() < self.deviation_probability:
            return axl.Action.D  # Randomly defect with a certain probability
        else:
            return self.last_opponent_action  # Otherwise, mirror the opponent's previous action

    def receive_match_attributes(self):
        # Set the deviation probability based on the match length
        self.deviation_probability = 0.1 + 0.05 * math.log(1 + len(self.history))

    def receive_tournament_attributes(self, match_lengths):
        # Initialize deviation probability based on the average match length
        self.deviation_probability = 0.1 + 0.05 * math.log(1 + sum(match_lengths) / len(match_lengths))

    def receive_game_parameters(self, game):
        # Set game parameters if needed
        pass
