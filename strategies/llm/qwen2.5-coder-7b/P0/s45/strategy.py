import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    name = "LLM Strategy"
    classifier = {
        'memory_depth': float('inf'),  # Infinite memory
        'stochastic': True,
        'long_run_time': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False
    }

    def __init__(self):
        super().__init__()
        self.cooperate_prob = 1.0

    def strategy(self, opponent):
        if not opponent.history:  # First move, cooperate
            return axl.Action.C
        
        # Calculate the probability of cooperating based on opponent's previous moves
        self.cooperate_prob *= math.exp(-0.1 * opponent.history.count(axl.Action.D))
        self.cooperate_prob = min(1.0, self.cooperate_prob)
        
        # Make the decision based on the calculated probability
        if self._random.random() < self.cooperate_prob:
            return axl.Action.C
        else:
            return axl.Action.D
