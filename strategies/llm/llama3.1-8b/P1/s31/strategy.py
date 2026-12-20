import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0 or self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.C
        else:
            if len(self.history) < 10:  # initial forgiveness period
                return axelrod.Action.C
            else:
                if opponent.history[-1] == axelrod.Action.D:
                    return axelrod.Action.D
                else:
                    return axelrod.Action.C
