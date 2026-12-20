import axelrod as axl

class LLMStrategy(axl.Player):
    name = "LLM Strategy"
    classifier = {
        "memory_depth": float("inf"),  # Does not depend on the opponent's move history
        "stochastic": False,
        "long_run_time": False,
        "inspects_source": False,
        "manipulates_source": False,
        "manipulates_state": False,
    }

    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C  # Start by cooperating
        elif opponent.history[-1] == axl.Action.D:
            return axl.Action.D  # If opponent defects, defect
        else:
            return self._random.choice([axl.Action.C, axl.Action.D])  # Randomly choose between cooperate and defect
