import axelrod as axl

class LLMStrategy(axl.Player):
    name = "LLMStrategy"
    
    def strategy(self, opponent):
        if not opponent.history:
            return axl.Action.C  # Start with cooperation
        elif opponent.history[-1] == axl.Action.D:
            return axl.Action.D  # Defect if opponent defects
        else:
            # Randomly decide to cooperate or defect with 50% probability
            return self._random.choice([axl.Action.C, axl.Action.D])
