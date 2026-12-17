import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not opponent.history:  # First move, always cooperate
            return axl.Action.C
        # Calculate the probability of cooperating based on opponent's history
        cooperate_ratio = opponent.cooperations / len(opponent.history)
        # If the opponent has cooperated more than 50% of the time, cooperate with a high probability
        if cooperate_ratio >= 0.5:
            return axl.Action.C if self._random.random() < 0.8 else axl.Action.D
        # Otherwise, defect with a higher probability
        else:
            return axl.Action.D if self._random.random() < 0.2 else axl.Action.C
