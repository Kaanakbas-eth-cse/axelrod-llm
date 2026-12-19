import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:  # If it's the first move
            return axelrod.Action.C  # Cooperate
        else:
            # Mirror the opponent's last move
            return opponent.history[-1]
