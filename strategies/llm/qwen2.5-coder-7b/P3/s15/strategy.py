import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not opponent.history:  # First round
            return axl.Action.C  # Cooperate
        
        # Randomly decide to cooperate or defect with a small probability
        if self._random.random() < 0.05:
            return axl.Action.C if self._random.random() < 0.5 else axl.Action.D
        
        # Copy opponent's last action with a small probability
        if self._random.random() < 0.05:
            return opponent.history[-1]
        
        # Main strategy: Tit for Tat with slight exploration
        return axl.Action.C if opponent.history[-1] == axl.Action.D else axl.Action.D
