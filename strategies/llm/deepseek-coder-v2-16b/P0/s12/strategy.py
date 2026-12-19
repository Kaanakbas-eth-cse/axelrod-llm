import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent has never cooperated, cooperate initially
        if not any(opponent.history):
            return axelrod.Action.C
        
        # Tit-for-tat strategy
        if not self.history:
            # If no history, cooperate
            return axelrod.Action.C
        elif opponent.history[-1] == axelrod.Action.C:
            # If opponent cooperated last round, cooperate
            return axelrod.Action.C
        else:
            # If opponent defected last round, defect
            return axelrod.Action.D
