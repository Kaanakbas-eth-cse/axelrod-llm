import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.cooperation_rate_threshold = 0.6
        self.cooperation_rate = 0.5

    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axelrod.Action.C
        
        self.cooperation_rate = (self.cooperation_rate * (len(opponent.history) - 1) + 
                                opponent.history[-1].value) / len(opponent.history)
        
        if self.cooperation_rate > self.cooperation_rate_threshold:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
