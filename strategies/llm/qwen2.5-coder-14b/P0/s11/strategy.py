import axelrod

class LLMStrategy(axelrod.Player):
    name = "LLMStrategy"
    
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        if opponent.history[-1] == axelrod.Action.C:
            if self._random.random() < 0.05:  # 5% chance to defect randomly
                return axelrod.Action.D
            return axelrod.Action.C
        else:
            return axelrod.Action.D
