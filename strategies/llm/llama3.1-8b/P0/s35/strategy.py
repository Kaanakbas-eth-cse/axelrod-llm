import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Use a memoryless Tit-for-Tat strategy with a small probability to defect
        if self.history and self.history[-1] == axelrod.Action.D and \
           opponent.history and opponent.history[-1] == axelrod.Action.D:
            # If both players have defected in the previous round, cooperate
            return axelrod.Action.C
        elif self.history and self.history[-1] == axelrod.Action.C and \
             opponent.history and opponent.history[-1] == axelrod.Action.C:
            # If both players have cooperated in the previous round, continue cooperating
            return axelrod.Action.C
        else:
            # Otherwise, mirror the opponent's previous action with a 90% probability
            return axelrod.Action.C if self._random.random() < 0.9 else axelrod.Action.D
