from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

 def strategy(self, opponent):
 if self.number_of_games <= 200:
 # Cooperate more in the beginning, then gradually shift towards defection
 cooperation_prob = min(1, 0.9 * (self.number_of_games / 200))

 if cooperation_prob > self.random():
 return Action.C
 else:
 return Action.D

 # Cooperate more when the opponent cooperates and defect more when the opponent defects
 if self.number_of_games > 200:
 cooperated_rounds = sum(1 for action in self.history if action == Action.C)
 opponent_cooperated_rounds = sum(1 for action in opponent.history if action == Action.C)

 # Averages over the last 20% of the game
 cooperated_average = (cooperated_rounds + opponent_cooperated_rounds) / 40
 cooperation_prob = cooperated_average + 0.1 * (cooperated_average - 0.5)

 if cooperation_prob > self.random():
 return Action.C
 else:
 return Action.D
