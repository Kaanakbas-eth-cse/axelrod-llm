import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent has not cooperated in the past, defect
        if not any(a == axelrod.Action.C for a in opponent.history):
            return axelrod.Action.D
        # Otherwise, if the opponent has a history of cooperation, cooperate
        elif all(a == axelrod.Action.C for a in opponent.history):
            return axelrod.Action.C
        # Use a random decision for the first move
        elif len(self.history) == 0:
            return axelrod.Action.C if self._random.random() < 0.5 else axelrod.Action.D
        # Otherwise, default to defect
        else:
            return axelrod.Action.D
