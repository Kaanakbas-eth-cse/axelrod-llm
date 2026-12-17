import axelrod as axl
import random

class LLMStrategy(axl.Player):
    name = "Tit-For-Tat with Random Defection"
    classifier = {
        'memory_depth': 1,
        'stochastic': True,
        'makes_use_of': set(),
        'long_run_time': False,
        'manipulates_state': False,
        'manipulates_opponent': False
    }

    def strategy(self, opponent):
        if len(self.history) == 0:
            return axl.Action.C  # Start by cooperating
        elif opponent.history[-1] == axl.Action.D:
            if self._random.random() < 0.05:  # Randomly defect 5% of the time
                return axl.Action.D
            else:
                return axl.Action.C  # Otherwise, mirror the opponent's last move
        else:
            return opponent.history[-1]
