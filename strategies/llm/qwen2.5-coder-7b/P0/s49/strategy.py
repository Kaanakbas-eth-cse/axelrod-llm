import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not self.history:  # First move
            return axl.Action.C
        elif self.history[-1] == axl.Action.D or opponent.history[-1] == axl.Action.D:
            return self._random.choice([axl.Action.C, axl.Action.D])  # Randomly choose
        else:
            return opponent.history[-1]  # Mirror the opponent's last move (Tit-For-Tat)
