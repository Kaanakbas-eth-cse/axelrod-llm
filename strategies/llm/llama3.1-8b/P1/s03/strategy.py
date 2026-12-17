import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return ax.Action.C

        my_history = self.history
        opp_history = opponent.history

        # Check if the opponent has cooperated last round
        if opp_history[-1] == ax.Action.C:
            # If I have not cooperated last round, cooperate this round
            if my_history[-1] == ax.Action.D:
                return ax.Action.C
            # If I have cooperated last round, defect this round
            else:
                return ax.Action.D
        # If the opponent has not cooperated last round, cooperate this round
        else:
            return ax.Action.C
