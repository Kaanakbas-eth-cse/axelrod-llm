import axelrod as axl

class LLMStrategy(axl.Player):
    name = 'LLM Strategy'
    classifier = {
        'memory_depth': 1,  # Memory-1: can remember the last action
        'stochastic': True,
        'long_run_time': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False
    }

    def strategy(self, opponent):
        if not self.history:  # First move: always cooperate
            return axl.Action.C
        if opponent.history[-1] == axl.Action.C:  # If opponent cooperated last round
            return axl.Action.C if self._random.random() < 0.8 else axl.Action.D
        else:  # If opponent defected last round
            return axl.Action.C if self._random.random() < 0.1 else axl.Action.D
