import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        my_history = self.history
        opponent_history = opponent.history
        if len(my_history) == 0 or len(opponent_history) == 0:
            return ax.Action.C
        my_past = my_history[-1]
        opponent_past = opponent_history[-1]
        if my_past == ax.Action.C and opponent_past == ax.Action.C:
            return ax.Action.C
        if my_past == ax.Action.C and opponent_past == ax.Action.D:
            return ax.Action.C
        if my_past == ax.Action.D and opponent_past == ax.Action.C:
            return ax.Action.C
        if my_past == ax.Action.D and opponent_past == ax.Action.D:
            return ax.Action.D
        return ax.Action.C
