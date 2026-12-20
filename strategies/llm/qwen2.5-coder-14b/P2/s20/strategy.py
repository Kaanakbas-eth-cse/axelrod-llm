import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Start with cooperation
        if len(self.history) == 0:
            return axelrod.Action.C
        
        # Calculate the ratio of cooperation from the opponent
        opponent_cooperation_rate = opponent.history.count(axelrod.Action.C) / len(opponent.history)
        
        # Randomly decide to cooperate or defect based on opponent's cooperation rate
        if self._random.random() < opponent_cooperation_rate:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
