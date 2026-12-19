import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Cooperate on the first move
        opponent_defects = sum(1 for action in opponent.history if action == axelrod.Action.D)
        opponent_cooperates = len(opponent.history) - opponent_defects
        if opponent_defects > opponent_cooperates:
            return axelrod.Action.D  # Defect if opponent has defected more often
        else:
            return axelrod.Action.C  # Cooperate otherwise
