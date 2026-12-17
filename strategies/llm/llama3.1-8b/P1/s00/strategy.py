import axelrod
import random

class LLMStrategy(axelrod.Player):
    """
    A strategy that plays Tit-for-Tat with forgiveness in the Iterated Prisoner's Dilemma.
    """

    def strategy(self, opponent):
        """
        Returns the next action (C or D) given the opponent's history of actions.

        :param opponent: The opponent's history of actions
        :return: The next action (C or D)
        """
        if len(self.history) == 0:
            # Start with cooperation
            return axelrod.Action.C

        # If the opponent cooperated in the last round, copy their action
        if self.history[-1] == axelrod.Action.C:
            return opponent.history[-1]

        # If the opponent defected, switch to defection
        return axelrod.Action.D
