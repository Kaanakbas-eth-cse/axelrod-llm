import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axl.Action.C  # Cooperate on the first move
        return opponent.history[-1]  # Mirror the opponent's last move
