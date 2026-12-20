import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        """
        Strategy based on mutual cooperation. 

        If opponent has never defected, cooperate. Otherwise, cooperate if opponent 
        has not defect in the last two rounds, otherwise defect.
        """
        # Get the opponent's past actions
        opponent_history = opponent.history

        # If opponent has never defected, cooperate
        if len(opponent_history) == 0 or opponent_history[-1] == ax.Action.C:
            return ax.Action.C

        # If opponent has never defect in the last two rounds, cooperate
        if len(opponent_history) > 1 and opponent_history[-1] == ax.Action.C and opponent_history[-2] == ax.Action.C:
            return ax.Action.C

        # Otherwise, defect
        return ax.Action.D
