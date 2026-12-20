import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent has not cooperated in the first 10 rounds, defect
        if len(opponent.history) < 10:
            return axelrod.Action.D
        # Otherwise, if the opponent has a history of cooperating, cooperate
        elif all(a == axelrod.Action.C for a in opponent.history):
            return axelrod.Action.C
        # Otherwise, use a random choice with a 70% probability to cooperate
        elif self._random.random() < 0.7:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
