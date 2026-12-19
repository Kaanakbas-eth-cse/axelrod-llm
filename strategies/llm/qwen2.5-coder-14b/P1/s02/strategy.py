import axelrod

class LLMStrategy(axelrod.Player):
    name = "LLMStrategy"

    def strategy(self, opponent):
        # On the first move, always cooperate
        if len(self.history) == 0:
            return axelrod.Action.C
        # Otherwise, mirror the opponent's last move
        return opponent.history[-1]
