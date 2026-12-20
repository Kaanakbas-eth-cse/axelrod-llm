import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axl.Action.C
        if self._random.random() < 0.1:  # Randomly choose D with 10% probability
            return axl.Action.D
        else:
            return opponent.history[-1]  # Otherwise, copy the opponent's last action
