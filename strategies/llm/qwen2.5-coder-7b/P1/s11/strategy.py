import axelrod as axl
import random

class LLMStrategy(axl.Player):
    name = "LLM Strategy"
    classifier = {
        'memory_depth': float('inf'),
        'stochastic': False,
        'inspects_history': True,
        'manipulates_opponent': False
    }

    def strategy(self, opponent):
        if not self.history:  # First move, cooperate
            return axl.Action.C
        elif opponent.history[-1] == axl.Action.D:  # Opponent defected, respond with defection
            return axl.Action.D
        else:  # Opponent cooperated, decide randomly based on history length
            return axl.Action.C if random.random() < 0.5 else axl.Action.D
