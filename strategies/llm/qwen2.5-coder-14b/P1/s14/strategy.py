import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Start by cooperating
        if not opponent.history:
            return axelrod.Action.C
        # Mirror the opponent's last move
        return opponent.history[-1]

    def __repr__(self):
        return "LLMStrategy"
