import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # Keep track of opponent's past actions
        opponent_history = opponent.history
        if len(opponent_history) == 0:
            # If opponent has no history, cooperate
            return ax.Action.C
        # Count the number of times opponent cooperated in the last 50 moves
        coops = sum(1 for action in opponent_history[-50:] if action == ax.Action.C)
        # If opponent cooperated more than 50% of the time, cooperate
        if coops > 25:
            return ax.Action.C
        # Otherwise, defect
        return ax.Action.D
