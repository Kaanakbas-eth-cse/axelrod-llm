import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:  # First move
            return axelrod.Action.C  # Cooperate
        else:
            # Tit-for-Tat strategy
            return opponent.history[-1]
