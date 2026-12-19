import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) < 2 or self.history[-1] == axelrod.Action.C:
            # If we've never interacted before or the opponent last played C, play C
            return axelrod.Action.C
        else:
            # If the opponent last played D, play D
            return axelrod.Action.D
        # Small chance to flip our previous action due to random mistake
        if self._random.random() < 0.05:
            return self.history[-1] ^ axelrod.Action.C
