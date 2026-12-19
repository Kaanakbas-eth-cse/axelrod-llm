import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # If the opponent cooperated in the previous round, cooperate as well
        if len(opponent.history) > 1 and opponent.history[-2] == ax.Action.C:
            return ax.Action.C
        # If the opponent defected in the previous round, defect
        elif len(opponent.history) > 1 and opponent.history[-2] == ax.Action.D:
            return ax.Action.D
        # If the history is empty, cooperate
        else:
            return ax.Action.C
