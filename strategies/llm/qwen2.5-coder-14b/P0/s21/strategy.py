import axelrod

class LLMStrategy(axelrod.Player):
    name = "LLMStrategy"

    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C  # Start with cooperation
        if len(self.history) < 10:
            return self.history[-1]  # Mirror the opponent's last action for the first 10 rounds

        # Calculate the ratio of defections in the opponent's history
        opponent_defection_rate = opponent.history.count(axelrod.Action.D) / len(opponent.history)
        
        # Randomly defect with a probability based on the opponent's defection rate
        if self._random.random() < opponent_defection_rate:
            return axelrod.Action.D
        else:
            return axelrod.Action.C

    def __repr__(self):
        return self.name
