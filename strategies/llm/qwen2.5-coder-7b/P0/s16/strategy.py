import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axl.Action.C  # Always start by cooperating
        elif len(opponent.history) == 1:
            return axl.Action.C  # Cooperate if opponent defected first
        elif opponent.history[-1] == axl.Action.D and opponent.history[-2] == axl.Action.C:
            return axl.Action.D  # Defect if opponent defected last and cooperated before that
        else:
            return axl.Action.C  # Otherwise, continue cooperating
