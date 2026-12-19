import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axelrod.Action.C  # Cooperate on the first move
        if self._random.random() < 0.9:  # 90% chance to cooperate
            return axelrod.Action.C
        else:
            return axelrod.Action.D  # 10% chance to defect
