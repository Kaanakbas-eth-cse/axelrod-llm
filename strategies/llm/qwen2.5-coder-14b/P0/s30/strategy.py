import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C
        if opponent.history[-1] == axelrod.Action.D:
            if self._random.random() < 0.05:  # 5% chance to forgive
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        return axelrod.Action.C
