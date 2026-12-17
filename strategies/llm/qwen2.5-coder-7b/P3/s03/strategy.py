import axelrod as axl

class LLMStrategy(axl.Player):
    name = "LLM Strategy"
    
    def strategy(self, opponent):
        if not self.history:  # First move, always cooperate
            return axl.Action.C
        elif len(self.history) < 5:  # Early game, mostly cooperate
            return axl.Action.C
        elif opponent.defections > opponent.cooperations:  # Opponent is defecting more, defect
            return axl.Action.D
        else:  # Opponent is cooperating more, continue cooperation
            return axl.Action.C
