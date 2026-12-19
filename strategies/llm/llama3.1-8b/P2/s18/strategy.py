import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:  # first move, cooperate
            return axelrod.Action.C
        else:
            if opponent.history[-1] == axelrod.Action.C:  # opponent cooperated last turn
                if self.history[-1] == axelrod.Action.C:  # and I did
                    return axelrod.Action.C  # continue cooperating
                else:
                    return axelrod.Action.D  # but I defected, switch to cooperation
            else:  # opponent defected last turn
                return axelrod.Action.C  # respond with cooperation
