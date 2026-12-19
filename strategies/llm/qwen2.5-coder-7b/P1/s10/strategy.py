import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        # Tit for Tat strategy: cooperate first, then mirror the opponent's previous move
        if len(self.history) == 0:
            return axl.Action.C
        else:
            return opponent.history[-1]
