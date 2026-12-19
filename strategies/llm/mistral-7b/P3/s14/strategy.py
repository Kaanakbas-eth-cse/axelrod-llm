from axelrod import Player, Action
import random, math

class LLMStrategy(Player):

 def strategy(self, opponent):
 if not hasattr(opponent, 'history'): return Action.C  # Check if 'history' attribute exists before accessing it

 # Check if the strategy is making a mistake
 if random.random() < 0.05:
 if self.history[-1] == Action.C:
 return Action.D if 'D' in opponent.history else Action.C
 else:
 if self.history[-1] == Action.D:
 return Action.C if 'D' in opponent.history else Action.D

 # By default, cooperate when the strategy is not making a mistake
 return Action.C
