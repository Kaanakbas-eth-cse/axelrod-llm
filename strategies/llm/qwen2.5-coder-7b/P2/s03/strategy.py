import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C
        else:
            last_opponent_move = opponent.history[-1]
            if last_opponent_move == axelrod.Action.D and self._random.random() < 0.1:
                return axelrod.Action.C
            else:
                return last_opponent_move
