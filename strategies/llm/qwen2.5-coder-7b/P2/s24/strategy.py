import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Start with cooperation
        if not self.history:
            return axelrod.Action.C
        
        # Calculate the ratio of cooperations from the opponent
        cooperation_rate = sum(1 for action in opponent.history if action == axelrod.Action.C) / len(opponent.history)
        
        # Adapt strategy based on cooperation rate
        if cooperation_rate > 0.8:
            return axelrod.Action.C  # Continue cooperating if the opponent cooperates frequently
        elif self._random.random() < 0.1:
            return axelrod.Action.D  # Occasionally defect to disrupt the opponent's strategy
        else:
            return axelrod.Action.C  # Otherwise, continue cooperating
