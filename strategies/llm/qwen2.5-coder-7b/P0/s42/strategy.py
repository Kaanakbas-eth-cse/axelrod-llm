import axelrod as axl

class LLMStrategy(axl.Player):
    name = "LLM Strategy"
    classifier = {
        'memory_depth': 1,  # Number of rounds memory used
        'stochastic': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False
    }

    def strategy(self, opponent: axl.Player) -> axl.Action:
        if self.history and opponent.history:
            if opponent.history[-1] == axl.Action.C:
                return axl.Action.C
            else:
                return axl.Action.D
        return axl.Action.C
