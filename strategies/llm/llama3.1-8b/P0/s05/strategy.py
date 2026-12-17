import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            # No history, so we play randomly
            return ax.Action.C if random.random() < 0.5 else ax.Action.D

        my_last_move = ax.Action.C if self.history[-1] == ax.Action.C else ax.Action.D
        opponent_last_move = ax.Action.C if opponent.history[-1] == ax.Action.C else ax.Action.D

        # Mirror the opponent's last move, but with some noise
        if random.random() < 0.2:
            return my_last_move

        # If the opponent defected last round, we mirror that
        if opponent_last_move == ax.Action.D:
            return my_last_move

        # Otherwise, we mirror the opponent's last move
        return ax.Action.C if opponent_last_move == ax.Action.C else ax.Action.D
