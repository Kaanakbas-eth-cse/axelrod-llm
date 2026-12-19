import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C
        last_opponent_action = opponent.history[-1]
        if last_opponent_action == axl.Action.D:
            return axl.Action.D
        elif self._random.random() < 0.05:
            return axl.Action.C
        else:
            return axl.Action.C
