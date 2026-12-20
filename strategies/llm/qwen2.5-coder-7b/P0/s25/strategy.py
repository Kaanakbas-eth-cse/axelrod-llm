import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        elif self._random.random() < 0.1:  # 10% chance to defect randomly
            return axelrod.Action.D
        else:
            return axelrod.Action.C
