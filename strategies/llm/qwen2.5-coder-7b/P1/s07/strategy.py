import axelrod as axl
import random

class LLMStrategy(axl.Player):
    name = "LLM Strategy"
    classifier = {
        'memory_depth': 1,  # We only remember the last move of our opponent
        'stochastic': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False,
    }

    def strategy(self, opponent):
        if not opponent.history:
            return axl.Action.C  # Cooperate on the first move
        else:
            # Cooperate if the opponent cooperated last round, defect otherwise
            # With a small probability, deviate randomly to avoid exploitation
            if self._random.random() < 0.1:  # 10% chance to deviate
                return axl.Action.D if opponent.history[-1] == axl.Action.C else axl.Action.C
            else:
                return opponent.history[-1]
