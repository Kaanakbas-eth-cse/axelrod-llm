import axelrod as axl

class LLMStrategy(axl.Player):
    name = "LLMStrategy"
    classifier = {
        'memory_depth': float('inf'),  # This strategy has perfect memory
        'stochastic': False,
        'inspects_opponent_history': True,
        'long_run_time': False,
        'manipulates_state': False,
        'manipulates_opponent_state': False
    }

    def strategy(self, opponent):
        if not opponent.history:
            return axl.Action.C  # Cooperate on the first move
        defect_rate = sum(1 for action in opponent.history if action == axl.Action.D) / len(opponent.history)
        return axl.Action.C if self._random.random() < defect_rate else axl.Action.D
