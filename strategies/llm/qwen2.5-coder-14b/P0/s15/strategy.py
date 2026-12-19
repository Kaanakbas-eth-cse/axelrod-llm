import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.name = "Tit for Tat"

    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Always cooperate on the first move
        return opponent.history[-1]  # Mirror the opponent's last move
