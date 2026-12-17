import axelrod as axl

class LLMStrategy(axl.Player):
    """Tit-for-Tat strategy in the iterated prisoner's dilemma."""

    name = 'Tit-for-Tat'
    classifier = {
        'memory_depth': 1,  # Number of rounds memory required
        'stochastic': False,
        'makes_use_of': set(),
        'long_run_time': False,
        'compensates_opponent': False,
        'inspects_opponent_history': True,
        'memorises_opponent_history': True,
        'manipulates_opponent': False
    }

    def strategy(self, opponent: axl.Player) -> axl.Action:
        """Cooperate on the first move and then mirror the opponent's previous move."""
        if not self.history:
            return axl.Action.C
        else:
            return opponent.history[-1]
