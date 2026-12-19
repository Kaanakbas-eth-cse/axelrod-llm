import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent has cooperated in the last 3 rounds, cooperate; otherwise, defect
        if len(opponent.history) >= 3:
            if all(x == 'C' for x in opponent.history[-3:]):
                return axelrod.Action.C
        return axelrod.Action.D
