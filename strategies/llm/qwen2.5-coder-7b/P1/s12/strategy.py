import axelrod as axl

class LLMStrategy(axl.Player):
    name = "Grudger"
    classifier = {
        'memory_depth': float('inf'),  # The memory required for the Grudger strategy is infinite
        'stochastic': False,
        'makes_use_of': set(),
        'long_run_time': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False
    }

    def strategy(self, opponent):
        if not opponent.history:
            return axl.Action.C  # Cooperate on the first move
        elif axl.Action.D in opponent.history:
            return axl.Action.D  # Defect if the opponent has ever defected
        else:
            return axl.Action.C  # Otherwise, continue to cooperate
