import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axl.Action.C
        num_coops = opponent.history.count(axl.Action.C)
        num_defs = opponent.history.count(axl.Action.D)
        return axl.Action.C if num_coops >= num_defs else axl.Action.D
