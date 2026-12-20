import axelrod as axl

class LLMStrategy(axl.Player):
    """
    A strategy for the iterated prisoner's dilemma that aims to maximize total score.
    This implementation uses a simple tit-for-tat strategy with a small probability of
    randomizing its response to avoid getting stuck in cycles with greedy strategies.
    """
    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C
        if self._random.random() < 0.01:  # 1% chance to randomize response
            return axl.Action.C if self._random.random() < 0.5 else axl.Action.D
        return opponent.history[-1]
