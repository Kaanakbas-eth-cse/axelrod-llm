import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent has not yet cooperated, cooperate to start cooperating
        if not any(action == 'C' for action in opponent.history):
            return axelrod.Action.C
        # Otherwise, use a simple tit-for-tat strategy
        if len(opponent.history) > 0 and opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
