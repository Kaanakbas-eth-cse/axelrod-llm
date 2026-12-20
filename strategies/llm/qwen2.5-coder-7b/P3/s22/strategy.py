import axelrod as axl

class LLMStrategy(axl.Player):
    name = "LLMStrategy"
    
    def strategy(self, opponent):
        if not self.history or not opponent.history:
            return axl.Action.C
        
        # Probability of defecting based on opponent's previous move
        defect_probability = 0.1 if opponent.history[-1] == axl.Action.C else 0.9
        
        # Flip the decision with a probability of 0.05
        if self._random.random() < 0.05:
            defect_probability = 1 - defect_probability
        
        return axl.Action.D if self._random.random() < defect_probability else axl.Action.C
