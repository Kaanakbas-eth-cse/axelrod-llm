import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axl.Action.C  # Start with cooperation
        elif opponent.history[-1] == axl.Action.D:
            return axl.Action.D  # Defect if the opponent defects
        else:
            return self._random.choice([axl.Action.C, axl.Action.D])  # Randomly choose between cooperation and defection
