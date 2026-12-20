import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return ax.Action.C  # If opponent has no history, cooperate

        opponent_cooperate_count = sum(1 for a in opponent.history if a == ax.Action.C)
        opponent_defect_count = len(opponent.history) - opponent_cooperate_count

        if opponent_defect_count == 0:
            # Opponent has cooperated every time, cooperate
            return ax.Action.C
        elif opponent_cooperate_count > opponent_defect_count:
            # Opponent cooperates more often than defects, cooperate
            return ax.Action.C
        else:
            # Opponent defects more often than cooperates, defect
            return ax.Action.D
