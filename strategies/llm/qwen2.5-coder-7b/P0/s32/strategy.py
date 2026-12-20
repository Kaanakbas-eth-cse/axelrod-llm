import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axl.Action.C
        return opponent.history[-1]
