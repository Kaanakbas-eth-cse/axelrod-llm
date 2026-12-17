import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) < 10:
            return axelrod.Action.C  # Cooperate initially to build trust
        if opponent.history[-10:].count(axelrod.Action.D) > opponent.history[-10:].count(axelrod.Action.C):
            return axelrod.Action.D  # Defect if opponent defects more than cooperates recently
        else:
            return axelrod.Action.C  # Otherwise, continue cooperating
