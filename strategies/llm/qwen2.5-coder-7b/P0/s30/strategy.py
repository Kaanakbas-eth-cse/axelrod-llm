import axelrod as axl

class LLMStrategy(axl.Player):
    name = "Adaptive Tit-for-Tat"
    classifier = {
        'memory_depth': float('inf'),  # The memory grows with the history
        'stochastic': True,
        'inspects_history': True,
        'manipulates_state': False,
        'manipulates_opponent': False,
    }

    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C  # Cooperate initially
        else:
            # Defect with probability 0.1 to prevent exploitation
            if self._random.random() < 0.1:
                return axl.Action.D
            else:
                return opponent.history[-1]  # Mimic the opponent's last move
