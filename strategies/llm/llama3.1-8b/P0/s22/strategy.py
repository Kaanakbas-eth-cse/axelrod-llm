import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Start by cooperating
        else:
            if self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.C  # Mirror the opponent's previous move
            else:
                return axelrod.Action.D  # Punish by defecting
