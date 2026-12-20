import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axl.Action.C
        else:
            return opponent.history[-1]
