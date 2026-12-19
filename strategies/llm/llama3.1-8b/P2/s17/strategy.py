import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Get the last move from both me and the opponent
        my_last_move = self.history[-1] if self.history else None
        opponent_last_move = opponent.history[-1] if opponent.history else None

        # If opponent last move is C and mine is C, keep cooperating
        if opponent_last_move == axelrod.Action.C and my_last_move == axelrod.Action.C:
            return axelrod.Action.C

        # If opponent has never cooperated before, defect
        if opponent_last_move != axelrod.Action.C:
            return axelrod.Action.D

        # If I have never cooperated before, defect
        if my_last_move != axelrod.Action.C:
            return axelrod.Action.D

        # Randomly choose between cooperate and defect if all else is equal
        return axelrod.Action.C if self._random.random() < 0.5 else axelrod.Action.D
