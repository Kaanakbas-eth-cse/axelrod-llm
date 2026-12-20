# Import necessary library
import axelrod

# Define the strategy class
class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If this is the first round, cooperate
        if not self.history:
            return axelrod.Action.C
        # For subsequent rounds, always cooperate
        return axelrod.Action.C
