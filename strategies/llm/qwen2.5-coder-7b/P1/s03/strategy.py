import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C  # Cooperate if opponent has no history
        elif opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D  # Defect if opponent defects last
        else:
            return axelrod.Action.C  # Cooperate otherwise
