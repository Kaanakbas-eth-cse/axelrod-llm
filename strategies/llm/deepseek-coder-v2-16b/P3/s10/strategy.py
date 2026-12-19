import axelrod
import random
import math

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Initialize a dictionary to keep track of the probabilities of cooperation
        if not hasattr(self, 'prob_coop'):
            self.prob_coop = {0: 0.5}  # Initialize with a 50% chance of cooperation

        # Update the probability of cooperation based on the history
        for i in range(len(self.history), 0, -1):
            if self.history[i-1] == 'C' and opponent.history[i-1] == 'C':
                if i == 1:  # If it's the first round, no need to update probabilities
                    break
                else:
                    self.prob_coop[i] = self.prob_coop[i-1]  # Continue the previous probability
            elif self.history[i-1] == 'C' and opponent.history[i-1] == 'D':
                self.prob_coop[i] = max(0.05, self.prob_coop[i-1] - 0.1)  # Decrease probability
            elif self.history[i-1] == 'D' and opponent.history[i-1] == 'C':
                self.prob_coop[i] = min(0.95, self.prob_coop[i-1] + 0.1)  # Increase probability
            elif self.history[i-1] == 'D' and opponent.history[i-1] == 'D':
                self.prob_coop[i] = self.prob_coop[i-1]  # Continue the previous probability

        # Generate a random number to decide between cooperate and defect
        random_num = self._random.random()
        for prob in sorted(self.prob_coop.keys()):
            if random_num < self.prob_coop[prob]:
                return axelrod.Action.C  # Cooperate
        return axelrod.Action.D  # Defect
