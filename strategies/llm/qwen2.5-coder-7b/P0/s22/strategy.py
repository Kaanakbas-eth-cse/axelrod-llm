import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not self.history:  # First move, cooperate
            return axl.Action.C
        else:
            return opponent.history[-1]  # Mirror the opponent's last move
