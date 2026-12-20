import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if self.history and opponent.history:
            my_past_action = self.history[-1]
            opponent_past_action = opponent.history[-1]
        else:
            my_past_action = ax.Action.C
            opponent_past_action = ax.Action.C

        if random.random() < 0.05:
            # Flip action due to mistake
            my_past_action = ax.Action.D if my_past_action == ax.Action.C else ax.Action.C
            opponent_past_action = ax.Action.D if opponent_past_action == ax.Action.C else ax.Action.C

        if opponent_past_action == ax.Action.D:
            # If opponent defected last round, defect for now
            return ax.Action.D
        else:
            # If opponent cooperated last round, cooperate for now
            return ax.Action.C
