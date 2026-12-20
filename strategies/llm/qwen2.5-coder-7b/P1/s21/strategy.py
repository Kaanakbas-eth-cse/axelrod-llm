import axelrod as axl

class LLMStrategy(axl.Player):
    name = 'LLM Strategy'
    classifier = {
        'memory_depth': float('inf'),  # The memory grows with the history
        'stochastic': True,
        'makes_use_of': [],
        'long_run_time': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False,
    }

    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C  # First move is always cooperate
        elif len(self.history) == 1:
            return opponent.history[0]  # Second move is opponent's first move
        else:
            last_opponent_action = opponent.history[-1]
            probability = 0.95 if last_opponent_action == axl.Action.C else 0.05
            if self._random.random() < probability:
                return last_opponent_action
            else:
                return axl.Action.D if last_opponent_action == axl.Action.C else axl.Action.C
