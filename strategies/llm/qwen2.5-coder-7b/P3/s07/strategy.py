import axelrod as axl

class LLMStrategy(axl.Player):
    name = 'LLM Strategy'
    classifier = {
        'memory_depth': float('inf'),
        'stochastic': True,
        'inspects_opponent_history': True,
        'manipulates_opponent': False
    }

    def strategy(self, opponent):
        if not opponent.history:
            return axl.Action.C
        if self._random.random() < 0.05:  # 5% chance to defect
            return axl.Action.D
        if 'C' not in opponent.history:  # If opponent defects to all
            return axl.Action.C
        return axl.Action.C if self._random.random() < (0.95 ** len(opponent.history)) else axl.Action.D
