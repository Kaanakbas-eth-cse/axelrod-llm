import axelrod as axl

class LLMStrategy(axl.Player):
    name = "LLM Strategy"
    classifier = {
        "memory_depth": 1,
        "stochastic": True,
        "long_run_time": False,
        "inspects_source": False,
        "manipulates_source": False,
        "manipulates_state": False,
    }

    def __init__(self):
        super().__init__()
        self.probability_to_defect = 0.1  # Chance to defect instead of copying opponent's move

    def strategy(self, opponent):
        if not self.history:  # First move, always cooperate
            return axl.Action.C

        opponent_last_move = opponent.history[-1]
        if self._random.random() < self.probability_to_defect:
            return axl.Action.D  # Defect with a certain probability
        else:
            return opponent_last_move  # Otherwise, copy opponent's last move
