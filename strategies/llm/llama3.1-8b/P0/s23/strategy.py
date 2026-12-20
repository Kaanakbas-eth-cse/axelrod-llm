import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Get the history of the player and the opponent
        my_history = self.history
        opponent_history = opponent.history
        
        # If the opponent has always cooperated, we also cooperate
        if len(opponent_history) >= 2 and opponent_history[-1] == axelrod.Action.C and opponent_history[-2] == axelrod.Action.C:
            return axelrod.Action.C
        
        # Cooperate if we've seen more cooperations than defections
        my_coops = len([a for a in my_history if a == axelrod.Action.C])
        my_defects = len([a for a in my_history if a == axelrod.Action.D])
        if my_coops > my_defects:
            return axelrod.Action.C
        
        # Otherwise, defect
        return axelrod.Action.D
