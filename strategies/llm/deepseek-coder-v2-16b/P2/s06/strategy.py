import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not hasattr(self, 'history'):
            self.history = []
        if not hasattr(opponent, 'history'):
            opponent.history = []
        
        # Append the action to the history
        self.history.append(axelrod.Action.C)
        opponent.history.append(axelrod.Action.C)
        
        # Always cooperate if the opponent's history is empty
        if not opponent.history:
            return axelrod.Action.C
        
        # If the opponent has cooperated in the past, continue cooperation
        if opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C
        
        # If the opponent has defected in the past, consider defecting
        return axelrod.Action.D
