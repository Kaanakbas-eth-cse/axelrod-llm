import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent's history is empty, default to cooperate
        if not opponent.history:
            return axelrod.Action.C
        
        # If the opponent has cooperated more than once, default to cooperate
        if opponent.history.count(axelrod.Action.C) > 1:
            return axelrod.Action.C
        
        # With a small probability, defect
        if self._random.random() < 0.1:
            return axelrod.Action.D
        
        return axelrod.Action.C
