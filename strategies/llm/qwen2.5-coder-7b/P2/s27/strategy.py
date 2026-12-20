import axelrod as axl

class LLMStrategy(axl.Player):
    name = "LLMStrategy"
    classifier = {
        'memory_depth': float('inf'),  # LLM strategies typically have infinite memory
        'stochastic': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False
    }

    def strategy(self, opponent):
        # If the opponent has cooperated at least once, cooperate
        if any(opponent.history) == axl.Action.C:
            return axl.Action.C
        # Otherwise, defect
        else:
            return axl.Action.D
