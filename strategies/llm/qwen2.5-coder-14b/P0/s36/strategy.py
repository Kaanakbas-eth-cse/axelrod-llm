import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.cooperation_rate = 0.8  # Initial probability to cooperate
        self.defection_threshold = 0.3  # Threshold to adjust cooperation rate

    def strategy(self, opponent):
        if not self.history:  # First move, always cooperate
            return axelrod.Action.C
        
        # Calculate the opponent's cooperation rate
        opponent_cooperation_rate = sum(1 for action in opponent.history if action == axelrod.Action.C) / len(opponent.history)
        
        # Adjust cooperation rate based on opponent's behavior
        if opponent_cooperation_rate < self.defection_threshold:
            self.cooperation_rate = max(0.1, self.cooperation_rate - 0.1)  # Decrease cooperation rate if opponent defects frequently
        else:
            self.cooperation_rate = min(0.9, self.cooperation_rate + 0.05)  # Increase cooperation rate if opponent cooperates

        # Decide action based on adjusted cooperation rate
        if self._random.random() < self.cooperation_rate:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
