from axelrod import Player, Action
import random, math

class LLMStrategy(Player):

 def strategy(self, opponent):

 if not self.history or not opponent.history:
 return Action.C  # Cooperate in the first round

 flipped_actions = 0

 for move in self.history[1:]:
 if move == Action.C:
 flipped_actions += random.uniform(0, 1) > 0.05

 for move in opponent.history[1:]:
 if move == Action.D:
 flipped_actions += random.uniform(0, 1) > 0.05

 if flipped_actions / (len(self.history) - 1) > 0.5:
 return Action.D  # Defect when opponent has flipped more than 50% of actions

 if len(self.history) > 2:  # Prevent division by zero
 diff = sum([1 if h[1] == Action.D else -1 for h in zip(self.history[-2:], opponent.history[-2:])])

 if diff >= 2:  # Cooperate if opponent's last two moves were both defective
 return Action.C

 return Action.D  # Default to defect
