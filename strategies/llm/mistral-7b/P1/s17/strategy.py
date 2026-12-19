from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

 def strategy(self, opponent):

 history_length = 10
 self_history = self.history[-history_length:]
 opponent_history = opponent.history[-history_length:]

 cooperate_opponent = sum([1 for action in opponent_history if action == Action.C])
 cooperate_self = sum([1 for action in self_history if action == Action.C])

 if cooperate_opponent > cooperate_self and self._random.random() < 0.3:
 return Action.D
 elif cooperate_opponent == cooperate_self and self._random.random() < 0.6:
 return Action.D
 else:
 return Action.C
