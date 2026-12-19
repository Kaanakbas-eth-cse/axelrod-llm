import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        if self._random.random() < 0.05:  # 5% chance to defect randomly
            return axelrod.Action.D
        return opponent.history[-1]  # Tit-for-Tat
