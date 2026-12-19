import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C  # Cooperate initially
        # Count the number of cooperations and defections by the opponent
        opponent_coops = opponent.history.count(axelrod.Action.C)
        opponent_defs = opponent.history.count(axelrod.Action.D)
        if opponent_coops >= opponent_defs:
            return axelrod.Action.C  # Cooperate if opponent has cooperated at least as much
        else:
            return axelrod.Action.D  # Defect if opponent has defected more

    def __repr__(self):
        return 'LLMStrategy'
