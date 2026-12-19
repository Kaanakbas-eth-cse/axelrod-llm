import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Check if opponent has cooperated in previous rounds
        if opponent.history:
            if opponent.history[-1] == axelrod.Action.C:
                # If opponent cooperated last round, cooperate
                if random.random() < 0.5:
                    return axelrod.Action.C
                else:
                    return axelrod.Action.D
            else:
                # If opponent defected last round, defect
                return axelrod.Action.D
        else:
            # If no history, cooperate randomly
            if random.random() < 0.5:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
