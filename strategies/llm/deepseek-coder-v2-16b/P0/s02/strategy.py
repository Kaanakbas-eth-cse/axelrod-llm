import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Check if the opponent is a copy of this strategy
        if len(opponent.history) > 0 and opponent.history[-1] == opponent.history[0]:
            return axelrod.Action.D if self._random.random() < 0.9 else axelrod.Action.C
        # Default to cooperating
        return axelrod.Action.C
