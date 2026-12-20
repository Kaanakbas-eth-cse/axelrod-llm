import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    name = "LLM Strategy"
    classifier = {
        'memory_depth': float('inf'),  # The memory grows as the opponent plays
        'stochastic': True,
        'inspects_opponent_history': True,
        'long_run_time': False,
        'manipulates_state': False,
        'manipulates_memory': False,
    }

    def __init__(self):
        super().__init__()
        self.opponent_history_length = 0
        self.probability_cooperate = 0.5  # Initial guess

    def strategy(self, opponent):
        self.opponent_history_length = len(opponent.history)
        if self.opponent_history_length == 0:
            return axl.Action.C  # Start with cooperation

        # Update the probability of cooperation based on the opponent's history
        cooperate_count = opponent.history.count(axl.Action.C)
        defect_count = opponent.history.count(axl.Action.D)
        total_moves = cooperate_count + defect_count
        if total_moves > 0:
            self.probability_cooperate = cooperate_count / total_moves

        # Choose action based on the updated probability
        if self._random.random() < self.probability_cooperate:
            return axl.Action.C
        else:
            return axl.Action.D
