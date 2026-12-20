import axelrod as axl

class LLMStrategy(axl.Player):
    name = "Tit-for-Tat"
    
    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C
        return opponent.history[-1]
