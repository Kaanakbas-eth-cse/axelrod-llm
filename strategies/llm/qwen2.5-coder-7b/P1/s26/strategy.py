import axelrod

class LLMStrategy(axelrod.Player):
    name = "LLMStrategy"
    classifier = {
        'memory_depth': float('inf'),  # Long memory
        'stochastic': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False,
    }

    def strategy(self, opponent):
        # Always defect
        return axelrod.Action.D
