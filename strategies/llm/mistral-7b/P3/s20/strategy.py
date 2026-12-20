from axelrod import Player, Action
import random

class LLMStrategy(Player):

 def strategy(self, opponent):
 # Probability of cooperating based on history length and randomness
 history_length = max(len(self.history), len(opponent.history))
 cooperation_prob = 0.4 + 0.2 * (history_length - 200) * (1 - self._random.random())

 # Cooperate or defect based on the probability
 if self._random.random() < cooperation_prob:
 return Action.C
 else:
 return Action.D
