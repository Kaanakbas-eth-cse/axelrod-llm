from axelrod import Player, Action
import random, math

class LLMStrategy(Player):

 def strategy(self, opponent):
 """
 Cooperate on the first move, then imitate opponent's past actions
 with a probability of 0.5, with randomness to avoid determinism.
 """
 if len(self.history) < 2:
 return Action.C

 past_actions = self.history[-2:] + opponent.history[-2:]
 flipped_actions = [axelrod.Action(1 - a.value) if random.random() < 0.05 else a for a in past_actions]
 flipped_opponent_actions = [a for a in flipped_actions if a != opponent.action(len(opponent.history) - 1)]
 action = Action.C if self.action(len(self.history) - 1) in flipped_opponent_actions else Action.D

 if random.random() < 0.5:
 return action

 opposite_action = Action.C if action == Action.D else Action.D
 return opposite_action if random.random() < 0.5 else action
