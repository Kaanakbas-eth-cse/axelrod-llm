import axelrod as axl
import random

class LLMStrategy(axl.Player):
    name = "LLMStrategy"
    classifier = {
        "memory_depth": 1,
        "stochastic": True,
        "makes_use_of": ["opponent_history"],
        "long_run_time": False,
        "manipulates_opponent": False,
    }

    def __init__(self):
        super().__init__()
        self.cooperate_probability = 0.95
        self.defect_probability = 0.05

    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C

        # Observe the opponent's previous move
        opponent_last_move = opponent.history[-1]

        # Decide the next move based on the opponent's last move and considering mistake probability
        if opponent_last_move == axl.Action.C:
            if self._random.random() < self.cooperate_probability:
                return axl.Action.C
            else:
                return axl.Action.D
        else:
            if self._random.random() < self.defect_probability:
                return axl.Action.D
            else:
                return axl.Action.C
