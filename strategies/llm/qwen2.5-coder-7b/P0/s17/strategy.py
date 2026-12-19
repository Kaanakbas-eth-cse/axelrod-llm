import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C  # Always cooperate on the first move
        elif self.history[-1] == axl.Action.C:
            return axl.Action.C  # Cooperate if the opponent cooperated last round
        else:
            if self._random.random() < 0.05:  # 5% chance of defecting randomly
                return axl.Action.D
            else:
                return axl.Action.C  # Otherwise, cooperate
