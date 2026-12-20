import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C  # Start with cooperation
        cooperation_rate = opponent.cooperations / len(opponent.history)
        if cooperation_rate > 0.5:
            return axelrod.Action.C  # Cooperate if the opponent cooperates more than 50% of the time
        else:
            return axelrod.Action.D  # Defect if the opponent cooperates less than or equal to 50% of the time
