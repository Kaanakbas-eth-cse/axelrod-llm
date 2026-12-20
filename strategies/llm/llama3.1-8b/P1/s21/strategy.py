import axelrod
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.last_opponent_move = None

    def strategy(self, opponent):
        # If no history, cooperate randomly
        if len(opponent.history) == 0:
            if self._random.random() < 0.5:
                return axelrod.Action.C
            else:
                return axelrod.Action.D

        # Repeat last move
        if self.last_opponent_move is None:
            return axelrod.Action.C
        else:
            return self.last_opponent_move

        # If opponent has defect twice in a row, defect once
        if len(opponent.history) >= 2 and opponent.history[-1] == axelrod.Action.D and opponent.history[-2] == axelrod.Action.D:
            return axelrod.Action.D

        # If opponent cooperated last round, defect this round
        if len(opponent.history) >= 1 and opponent.history[-1] == axelrod.Action.C:
            self.last_opponent_move = axelrod.Action.D
            return self.last_opponent_move
        else:
            self.last_opponent_move = None
            return axelrod.Action.C
