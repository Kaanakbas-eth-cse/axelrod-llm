import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent's history is empty, default to cooperate
        if not opponent.history:
            return axelrod.Action.C
        
        # Calculate the ratio of defections in the opponent's history
        defections = sum(action == axelrod.Action.D for action in opponent.history)
        ratio = defections / len(opponent.history)
        
        # If the ratio of defections is greater than 0.5, defect; otherwise, cooperate
        if ratio > 0.5:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
