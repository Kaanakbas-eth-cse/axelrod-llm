import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not hasattr(self, 'history'):
            return axelrod.Action.C
        
        # Check if opponent's history is longer, and if so, store the last action
        if len(opponent.history) > len(self.history):
            last_opponent_action = opponent.history[-1]
        else:
            last_opponent_action = None
        
        # If opponent's history is longer, use the last action of the opponent
        if last_opponent_action is not None:
            return last_opponent_action
        
        # Otherwise, default to cooperating
        return axelrod.Action.C
