import axelrod as axl
import math
import random

class LLMStrategy(axl.Player):
    name = "LLMStrategy"
    classifier = {
        'memory_depth': float('inf'),
        'stochastic': False,
        'makes_use_of': set(),
        'long_run_time': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False
    }

    def strategy(self, opponent):
        # Always cooperate initially
        if not self.history:
            return axl.Action.C
        
        # Calculate the number of rounds played so far
        total_rounds = len(self.history)
        
        # If the number of rounds is a multiple of 4, defect
        if total_rounds % 4 == 0:
            return axl.Action.D
        
        # Otherwise, cooperate
        return axl.Action.C
