import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        """
        My strategy for the iterated prisoner's dilemma.
        """
        # If it's the first round, cooperate
        if len(self.history) == 0:
            return axelrod.Action.C

        # Get the opponent's last action
        opponent_last_action = opponent.history[-1]

        # If the opponent defected twice in a row, defect
        if (len(self.history) >= 2 and 
            self.history[-1] == axelrod.Action.D and 
            self.history[-2] == axelrod.Action.D):
            return axelrod.Action.D

        # Otherwise, mirror the opponent's last action
        return opponent_last_action
