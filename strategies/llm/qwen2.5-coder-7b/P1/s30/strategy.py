import axelrod as axl

class LLMStrategy(axl.Player):
    name = "Tit-for-Tat"
    
    def strategy(self, opponent: axl.Player) -> axl.Action:
        if not self.history:
            return axl.Action.C
        else:
            return opponent.history[-1]
