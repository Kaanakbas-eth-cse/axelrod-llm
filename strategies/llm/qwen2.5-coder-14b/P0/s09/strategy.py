import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Start with cooperation
        if not self.history:
            return axelrod.Action.C
        # Mirror the opponent's last action
        return opponent.history[-1]
