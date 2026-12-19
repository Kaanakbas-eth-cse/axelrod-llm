import axelrod
import random

class LLMStrategy(axelrod.Player):
    name = "LLMStrategy"

    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C  # Cooperate on the first move

        # Calculate the proportion of times the opponent has cooperated
        cooperation_rate = opponent.history.count(axelrod.Action.C) / len(opponent.history)

        # Cooperate with a higher probability if the opponent has cooperated more than 50% of the time
        if cooperation_rate > 0.5:
            if self._random.random() < 0.8:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        else:
            if self._random.random() < 0.3:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
