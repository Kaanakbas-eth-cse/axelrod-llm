import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axl.Action.C
        elif len(opponent.history) == 0:
            return axl.Action.D
        else:
            if opponent.history[-1] == axl.Action.D:
                return axl.Action.D
            else:
                return axl.Action.C
