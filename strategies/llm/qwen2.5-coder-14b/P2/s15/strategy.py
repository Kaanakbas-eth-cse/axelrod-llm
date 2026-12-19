import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Initialize the first move as cooperation
        if not self.history:
            return axelrod.Action.C
        
        # Count the number of cooperations and defections by the opponent
        opponent_cooperations = sum(1 for action in opponent.history if action == axelrod.Action.C)
        opponent_defections = sum(1 for action in opponent.history if action == axelrod.Action.D)
        
        # If the opponent has cooperated more than defected, cooperate; otherwise, defect
        if opponent_cooperations > opponent_defections:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
