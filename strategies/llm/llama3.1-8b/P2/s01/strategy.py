import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) < 2:
            # If we don't know the opponent's first move, we'll cooperate.
            return axelrod.Action.C
        else:
            # Otherwise, mirror the opponent's last move, with a slight
            # probability of cooperation if the opponent last cooperated.
            if self._random.random() < 0.1:
                return axelrod.Action.C
            else:
                return opponent.history[-1]
