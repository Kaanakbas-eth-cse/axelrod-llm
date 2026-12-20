import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent's history is empty, cooperate as a default action
        if not opponent.history:
            return axelrod.Action.C
        
        # If the opponent has cooperated in the last 3 rounds, cooperate
        if all(opponent.history[-3:]):
            return axelrod.Action.C
        else:
            return axelrod.Action.D
