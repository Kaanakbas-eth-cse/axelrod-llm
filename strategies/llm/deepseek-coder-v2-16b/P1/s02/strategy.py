import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        if len(opponent.history) > 0:
            if self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.C
            if self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.D:
                return axelrod.Action.D
            if self.history[-1] == axelrod.Action.D and opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.D
            if self.history[-1] == axelrod.Action.D and opponent.history[-1] == axelrod.Action.D:
                if self._random.random() < 0.1:  # 10% chance to defect
                    return axelrod.Action.D
        return axelrod.Action.C
