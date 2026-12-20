import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Cooperate if the opponent cooperated in the last round
        if len(opponent.history) > 1 and opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        # Cooperate with a 2/3 probability
        return axelrod.Action.C if self._random.random() < 2/3 else axelrod.Action.D
