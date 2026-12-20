import axelrod

class LLMStrategy(axelrod.Player):
    name = "LLMStrategy"
    
    def __init__(self):
        super().__init__()
        self.exploration_rate = 1.0  # Initial exploration rate

    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C  # Start by cooperating
        
        # Update exploration rate (decreasing over time)
        self.exploration_rate = max(0.05, self.exploration_rate - 0.005)
        
        # Random exploration with probability equal to exploration_rate
        if self._random.random() < self.exploration_rate:
            return axelrod.Action.D
        
        # Mirror opponent's last move
        return opponent.history[-1]
