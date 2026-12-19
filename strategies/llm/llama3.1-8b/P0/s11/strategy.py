import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        history = self.history[-2:]  # last two actions

        if history == [(axelrod.Action.C, axelrod.Action.C), (axelrod.Action.C, axelrod.Action.C)]:
            # opponent cooperated in the last two rounds, I'll cooperate too
            return axelrod.Action.C
        elif history == [(axelrod.Action.C, axelrod.Action.C), (axelrod.Action.C, axelrod.Action.D)]:
            # opponent defected in the last round, I'll defect too
            return axelrod.Action.D
        elif history == [(axelrod.Action.C, axelrod.Action.D), (axelrod.Action.C, axelrod.Action.C)]:
            # opponent defected in the last round, I'll cooperate this time
            return axelrod.Action.C
        elif history == [(axelrod.Action.C, axelrod.Action.D), (axelrod.Action.C, axelrod.Action.D)]:
            # opponent defected in the last two rounds, I'll defect this time
            return axelrod.Action.D
        else:
            # I'll start with cooperation
            return axelrod.Action.C
