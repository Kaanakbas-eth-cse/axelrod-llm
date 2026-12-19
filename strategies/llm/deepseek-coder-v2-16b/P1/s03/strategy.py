import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not hasattr(self, 'history'):
            self.history = []
        if not hasattr(opponent, 'history'):
            opponent.history = []
        
        # If the opponent has a history of cooperating, cooperate
        if any(opponent_action == axelrod.Action.C for opponent_action in opponent.history):
            return axelrod.Action.C
        
        # Otherwise, defect
        return axelrod.Action.D
