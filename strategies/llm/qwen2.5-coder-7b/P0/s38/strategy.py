import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C  # Cooperate on the first move
        else:
            return opponent.history[-1]  # Mirror the opponent's previous move
