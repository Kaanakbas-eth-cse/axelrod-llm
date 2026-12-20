import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:  # First move: Cooperate
            return axelrod.Action.C

        # Calculate the probability of cooperating based on opponent's history
        cooperate_count = opponent.history.count(axelrod.Action.C)
        defect_count = opponent.history.count(axelrod.Action.D)
        if cooperate_count + defect_count == 0:
            cooperate_probability = 0.5  # Equal chance if history is empty
        else:
            cooperate_probability = cooperate_count / (cooperate_count + defect_count)

        # Apply mutation rate
        mutation = self._random.random() < 0.05
        if mutation:
            return axelrod.Action.D if cooperate_probability > 0.5 else axelrod.Action.C

        # Otherwise, decide based on the probability
        return axelrod.Action.C if self._random.random() < cooperate_probability else axelrod.Action.D
