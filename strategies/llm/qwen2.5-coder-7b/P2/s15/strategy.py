import axelrod as axl

class LLMStrategy(axl.Player):
    name = "LLMStrategy"
    classifier = {
        "memory_depth": float("inf"),  # LLM strategies can remember any number of rounds
        "stochastic": False,
        "long_run_time": False,
        "inspects_source": False,
        "manipulates_source": False,
        "manipulates_state": False,
    }

    def strategy(self, opponent):
        # This is a simple example of a strategy that cooperates if the opponent has cooperated more than 70% of the time
        if len(opponent.history) > 0:
            cooperation_rate = opponent.cooperations / len(opponent.history)
            if cooperation_rate > 0.7:
                return axl.Action.C
            else:
                return axl.Action.D
        else:
            return axl.Action.C  # Start by cooperating
