import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent always defects, cooperate
        if all(action == axelrod.Action.D for action in opponent.history[-5:]):
            return axelrod.Action.C
        # If opponent defects in the last round, defect
        if opponent.history and opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        # Cooperate if opponent cooperated in the last round
        if opponent.history and opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        # Randomize otherwise
        return axelrod.Action.random()
