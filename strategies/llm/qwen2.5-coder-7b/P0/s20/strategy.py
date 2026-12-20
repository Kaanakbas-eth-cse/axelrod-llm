import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C  # Start by cooperating
        else:
            return opponent.history[-1]  # Mimic the opponent's last move
