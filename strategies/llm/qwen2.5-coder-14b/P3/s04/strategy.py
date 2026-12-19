import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.cooperate_count = 0
        self.defect_count = 0

    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        if len(self.history) < 50:
            return axelrod.Action.C
        if len(self.history) >= 50:
            self.cooperate_count = sum(1 for move in self.history if move == axelrod.Action.C)
            self.defect_count = len(self.history) - self.cooperate_count
            if self.cooperate_count > self.defect_count:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
