import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:  # First move is always cooperate
            return axelrod.Action.C
        else:
            # Return the opponent's last action
            return opponent.history[-1]
