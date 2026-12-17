import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent: axl.Player) -> axl.Action:
        if not self.history:  # First move, always cooperate
            return axl.Action.C
        elif self.history[-1] == axl.Action.D:  # Opponent defected last round
            if self._random.random() < 0.1:  # 10% chance of cooperating
                return axl.Action.C
            else:
                return axl.Action.D
        else:  # Opponent cooperated last round
            return axl.Action.C
