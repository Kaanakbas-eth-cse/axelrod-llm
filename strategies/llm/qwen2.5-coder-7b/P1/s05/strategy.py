import axelrod as axl

class LLMStrategy(axl.Player):
    def __init__(self):
        super().__init__()
        self.name = "LLM Strategy"
        self.classifier = {
            'memory_depth': 1,
            'stochastic': True,
            'inspects_opponent_history': False,
            'long_run_time': False,
            'manipulates_state': False,
            'manipulates_opponent_state': False,
        }
    
    def strategy(self, opponent):
        # Tit-For-Tat with a bit of randomness to avoid getting stuck in cycles
        if not self.history:
            return axl.Action.C  # First move is always C
        elif len(self.history) == 1:
            return opponent.history[-1]  # Second move is a copy of the opponent's first move
        else:
            # Randomly decide between TFT and randomizing the response with 10% chance
            if self._random.random() < 0.1:
                return self._random.choice([axl.Action.C, axl.Action.D])
            else:
                return opponent.history[-1]
