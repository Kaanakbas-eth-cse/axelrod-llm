import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        my_history = self.history
        opponent_history = opponent.history

        # Check for the last actions
        if len(my_history) >= 1 and len(opponent_history) >= 1:
            my_last_action = my_history[-1]
            opponent_last_action = opponent_history[-1]

            # If opponent last played C, play C with high probability
            if opponent_last_action == ax.Action.C:
                return ax.Action.C if self._random.random() < 0.9 else ax.Action.D

            # If opponent last played D, play D with moderate probability
            elif opponent_last_action == ax.Action.D:
                return ax.Action.D

            # If opponent last played D and my last action was D, play C
            elif opponent_last_action == ax.Action.D and my_last_action == ax.Action.D:
                return ax.Action.C

        # If opponent has never played before, play C
        else:
            return ax.Action.C
