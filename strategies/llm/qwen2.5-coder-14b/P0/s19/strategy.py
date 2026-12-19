import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        else:
            # Randomly decide with a 10% chance to defect to break cycles
            if self._random.random() < 0.1:
                return axelrod.Action.D
            else:
                return opponent.history[-1]
