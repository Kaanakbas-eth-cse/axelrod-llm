import axelrod as axl

class LLMStrategy(axl.Player):
    name = 'Tit For Tat'
    
    def strategy(self, opponent):
        if not self.history:  # First move
            return axl.Action.C
        else:
            return opponent.history[-1]
