from axelrod import Player, Action
import math, random, sys

class LLMStrategy(Player):

 def __init__(self, _id, conf={}):
 super().__init__(_id, conf)

 def strategy(self, opponent):
 rounds_played = int(len(self.history) / 4)

 if rounds_played == 0:
 return Action.C

 if self.history[-1] == opponent.history[-1] == Action.C:
 if rounds_played % 4 == 0:
 return Action.D

 if rounds_played % 4 == 1:
 avg_opponent = sum(opponent.history[-4:]) / 4
 avg_self = sum(self.history[-4:]) / 4

 if avg_opponent < 0.5 and avg_self > 0.5:
 return Action.D

 return Action.C
