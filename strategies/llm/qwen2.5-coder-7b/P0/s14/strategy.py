import axelrod as axl

class LLMStrategy(axl.Player):
    name = "LLMStrategy"
    
    def strategy(self, opponent: axl.Player) -> axl.Action:
        # Cooperate on the first move
        if not self.history:
            return axl.Action.C
        
        # Decide to defect randomly with a probability of 1/100
        if self._random.random() < 0.01:
            return axl.Action.D
        
        # Otherwise, mimic the opponent's last move
        return opponent.history[-1]
