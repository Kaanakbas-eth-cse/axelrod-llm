import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C
        else:
            # Mirror the opponent's last move with a small probability of defecting randomly
            if self._random.random() < 0.05:
                return axelrod.Action.D
            else:
                return opponent.history[-1]
