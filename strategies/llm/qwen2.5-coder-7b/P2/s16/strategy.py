import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Cooperate on the first move
        if not self.history:
            return axelrod.Action.C
        # Mirror the opponent's previous move
        return opponent.history[-1]
