from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

 def strategy(self, opponent):

 # Cooperate if the proportion of previous cooperative actions is greater than 50%
 if sum([1 for action in self.history if action == Action.C] > len(self.history) // 2):
 return Action.C

 # If the strategy is unknown, cooperate
 elif sum([1 for opponent_profile in opponent.history if opponent_profile[0] is None]) > len(opponent.history) // 2:
 return Action.C

 # Cooperate if the opponent cooperated more in the previous round
 elif sum([1 for action in opponent.history[-1:] if action == Action.C]) > sum([1 for action in opponent.history[-1:] if action == Action.D]):
 return Action.C

 # Defect otherwise
 else:
 return Action.D
