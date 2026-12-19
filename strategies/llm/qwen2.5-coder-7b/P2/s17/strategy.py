import axelrod as axl

class LLMStrategy(axl.Player):
    name = "LLMStrategy"
    classifier = {
        "memory_depth": float('inf'),
        "stochastic": False,
        "long_run_time": False,
        "inspects_source": False,
        "manipulates_source": False,
        "manipulates_state": False,
    }

    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C  # Cooperate on the first move
        if self.history[-1] == axl.Action.D and opponent.history[-1] == axl.Action.D:
            return axl.Action.C  # Cooperate after a double defect
        if self.history[-1] == axl.Action.C and opponent.history[-1] == axl.Action.C:
            return axl.Action.C  # Cooperate after a mutual cooperation
        return axl.Action.D  # Defect in other cases
