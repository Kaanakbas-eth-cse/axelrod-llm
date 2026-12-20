import axelrod

class LLMStrategy(axelrod.Player):
    """
    An iterated prisoner's dilemma strategy based on a simple learning mechanism.
    """

    def strategy(self, opponent):
        """
        Decide whether to cooperate or defect based on the opponent's past actions.
        """
        # Calculate the probability of cooperating based on the opponent's recent actions
        recent_cooperation = sum(1 for action in opponent.history[-20:] if action == axelrod.Action.C) / 20
        cooperate_prob = 0.5 + recent_cooperation * 0.1

        # Introduce a small probability of flipping due to the mistake rate
        cooperate_prob = max(0, min(1, cooperate_prob * (1 - self._random.random() * 0.05)))

        # Cooperate if the random number is below the probability
        if self._random.random() < cooperate_prob:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
