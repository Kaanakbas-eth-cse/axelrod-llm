import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axl.Action.C  # Cooperate on the first move
        if opponent.history[-1] == axl.Action.D:
            return axl.Action.D  # Defect if opponent defects
        return axl.Action.C  # Otherwise, cooperate
