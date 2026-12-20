from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

 def strategy(self, opponent):

 # Calculate the score of the current game
 game_score = sum(map(sum, zip(self.history, opponent.history)))

 # Calculate the average score of the previous games
 avg_score = sum(map(sum, zip(self.history[:-200], opponent.history[:-200]))) / 2

 # If the current game score is significantly different from the average score,
 # defect. Otherwise, cooperate.
 if abs(game_score - avg_score) > 2:
 return Action.D

 return Action.C
