import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        else:
            # Randomly decide with a small probability to defect
            if self._random.random() < 0.05:
                return axelrod.Action.D
            else:
                return opponent.history[-1]
