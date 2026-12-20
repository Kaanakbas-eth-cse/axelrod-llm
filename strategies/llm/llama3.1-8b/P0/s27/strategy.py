import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axelrod.Action.C

        # Get my history and opponent's history
        my_history = self.history
        opponent_history = opponent.history

        # Get the last actions of me and my opponent
        last_me = my_history[-1]
        last_opponent = opponent_history[-1]

        # If opponent has defected against me, defect this round
        if last_opponent == axelrod.Action.D:
            return axelrod.Action.D

        # If I defected against my opponent, cooperate this round
        if last_me == axelrod.Action.D:
            return axelrod.Action.C

        # Cooperate by default
        return axelrod.Action.C
