from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

 def strategy(self, opponent):
 actions = {
 'C': {'C': 3, 'D': 0},
 'D': {'C': 5, 'D': 1}
 }

 past_opponent_moves = opponent.history[-100:]
 past_self_moves = self.history[-100:]

 past_opponent_cooperate = sum(1 for move in past_opponent_moves if move == Action.C)
 past_self_cooperate = sum(1 for move in past_self_moves if move == Action.C)

 if past_self_cooperate >= 80 and past_opponent_cooperate >= 80:
 return Action.C

 average_opponent = sum(actions[self.last_action][opponent_action] for opponent_action in past_opponent_moves) / past_opponent_cooperate
 average_self = sum(actions[self_action][opponent.last_action] for self_action in past_self_moves) / past_self_cooperate

 if average_opponent > average_self:
 return Action.D

 return Action.C
