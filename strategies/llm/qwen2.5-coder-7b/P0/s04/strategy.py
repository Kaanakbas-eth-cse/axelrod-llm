import axelrod as axl

class LLMStrategy(axl.Player):
    name = "LLMStrategy"
    classifier = {
        'memory_depth': float('inf'),  # The strategy does not rely on the opponent's history beyond the current round.
        'stochastic': True,           # Uses random numbers.
        'inspects_history': False,     # Does not inspect the opponent's history.
    }

    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C  # Start by cooperating
        elif opponent.history[-1] == axl.Action.D:
            return axl.Action.D  # Defect if the opponent defected last
        else:
            if self._random.random() < 0.1:
                return axl.Action.D  # Randomly defect 10% of the time
            else:
                return axl.Action.C  # Otherwise, cooperate
