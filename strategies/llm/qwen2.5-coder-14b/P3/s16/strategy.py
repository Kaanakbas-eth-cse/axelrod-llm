import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.cooperation_rate = 0.8  # Initial probability of cooperation
        self.memory_length = 10  # Consider the last 10 moves for decision-making

    def strategy(self, opponent):
        if len(self.history) < self.memory_length:
            # Cooperate in the first few rounds to establish a pattern
            return axelrod.Action.C
        
        # Calculate the opponent's cooperation rate in the recent history
        recent_history = opponent.history[-self.memory_length:]
        opponent_cooperation_rate = recent_history.count(axelrod.Action.C) / len(recent_history)
        
        # Adjust cooperation probability based on opponent's behavior
        if opponent_cooperation_rate > 0.5:
            self.cooperation_rate = 0.9
        else:
            self.cooperation_rate = 0.3
        
        # Introduce noise to simulate mistakes
        if self._random.random() < 0.05:
            return axelrod.Action.D if self.cooperation_rate > 0.5 else axelrod.Action.C
        
        # Decide action based on adjusted cooperation rate
        return axelrod.Action.C if self._random.random() < self.cooperation_rate else axelrod.Action.D
