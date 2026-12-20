import axelrod as axl
import random

class LLMStrategy(axl.Player):
    name = "LLMStrategy"
    classifier = {
        'memory_depth': 0,  # We do not remember the history of the opponent
        'stochastic': False,
        'inspects_opponent_history': False,
        'long_run_time': False,
        'manipulates_opponent': False
    }

    def strategy(self, opponent):
        # Always cooperate
        return axl.Action.C
