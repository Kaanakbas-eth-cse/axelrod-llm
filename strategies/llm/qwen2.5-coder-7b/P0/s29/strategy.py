import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C  # Start by cooperating
        cooperation_rate = opponent.history.count(axelrod.Action.C) / len(opponent.history)
        defect_probability = 0.2 + 0.8 * cooperation_rate  # Adjust based on opponent's cooperation rate
        if self._random.random() < defect_probability:
            return axelrod.Action.D  # Defect with probability defect_probability
        else:
            return axelrod.Action.C  # Otherwise, cooperate
