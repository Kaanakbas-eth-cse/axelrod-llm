import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        # Cooperate on the first move
        if not self.history:
            return axl.Action.C
        # Mimic the opponent's last move
        return opponent.history[-1]
