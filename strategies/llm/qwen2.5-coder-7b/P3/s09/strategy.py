import axelrod

class LLMStrategy(axelrod.Player):
    name = "Noisy Tit-for-Tat"
    classifier = {
        "memory_depth": 1,
        "stochastic": True,
        "long_run_time": False,
        "manipulates_opponent": False,
        "inspects_source": False,
    }

    def strategy(self, opponent):
        if not self.history:  # First move: always cooperate
            return axelrod.Action.C
        else:
            last_opponent_move = opponent.history[-1]
            # With probability 0.05, defect regardless of the opponent's move
            if self._random.random() < 0.05:
                return axelrod.Action.D
            else:
                # Otherwise, cooperate or defect based on the opponent's last move
                return last_opponent_move
