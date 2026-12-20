import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C
        else:
            recent_opponent_move = opponent.history[-1]
            if recent_opponent_move == axelrod.Action.C:
                return axelrod.Action.C if self._random.random() > 0.2 else axelrod.Action.D
            else:
                return axelrod.Action.D if self._random.random() > 0.1 else axelrod.Action.C
