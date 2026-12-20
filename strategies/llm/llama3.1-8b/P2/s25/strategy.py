import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history or opponent.history[-1] == axelrod.Action.C:
            # Cooperate on the first move or if the opponent cooperated last
            return axelrod.Action.C
        else:
            # Keep track of the last 5 rounds
            if len(self.history) < 5:
                return opponent.history[-1]
            else:
                # Cooperate with probability 0.8 if the opponent has defected 3 times
                if self.history[-1] == axelrod.Action.D and opponent.history[-5:-1].count(axelrod.Action.D) == 3:
                    return random.choice([axelrod.Action.C, axelrod.Action.D]) if self._random.random() < 0.8 else axelrod.Action.D
                else:
                    return opponent.history[-1]
