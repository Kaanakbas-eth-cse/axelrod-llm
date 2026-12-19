# Import necessary libraries
import random
import axelrod

# Define the strategy class inheriting from axelrod.Player
class LLMStrategy(axelrod.Player):
    name = 'LLMStrategy'

    def strategy(self, opponent):
        # Initialize the probability of cooperation
        cooperate_prob = 0.5

        # Update the cooperation probability based on past interactions
        for i in range(min(len(self.history), len(opponent.history))):
            if self.history[i] == axelrod.Action.C and opponent.history[i] == axelrod.Action.D:
                cooperate_prob -= 0.1
            elif self.history[i] == axelrod.Action.D and opponent.history[i] == axelrod.Action.C:
                cooperate_prob += 0.1

        # Ensure the probability stays within [0, 1]
        cooperate_prob = max(0, min(1, cooperate_prob))

        # Randomly decide to cooperate or defect based on the probability
        return axelrod.Action.C if random.random() < cooperate_prob else axelrod.Action.D
