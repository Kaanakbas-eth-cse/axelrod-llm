import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If there is no history, cooperate randomly
        if len(opponent.history) == 0:
            return axelrod.Action.C if self._random.random() < 0.5 else axelrod.Action.D
        # Mirror the opponent's last move unless they defected in the last round
        else:
            if opponent.history[-1] == axelrod.Action.D:
                return axelrod.Action.D
            else:
                return opponent.history[-1]
