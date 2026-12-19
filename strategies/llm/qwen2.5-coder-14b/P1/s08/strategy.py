import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Start by cooperating
        if not self.history:
            return axelrod.Action.C
        
        # Mirror the opponent's last action with a small probability of defecting
        if self._random.random() < 0.05:
            return axelrod.Action.D
        else:
            return opponent.history[-1]
