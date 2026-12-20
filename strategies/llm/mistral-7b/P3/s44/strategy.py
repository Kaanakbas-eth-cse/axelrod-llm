from axelrod import Action, Player, Game
import math, random

class LLMStrategy(Player):

 def strategy(self, opponent):
 if not self.history or not opponent.history:
 return Action.C

 defiance = sum(1 for _ in zip(self.history, opponent.history) if a != b for a, b in zip(reversed(self.history), reversed(opponent.history)))
 cooperation = sum(1 for _ in zip(self.history, opponent.history) if a == b for a, b in zip(reversed(self.history), reversed(opponent.history)))
 total_rounds = cooperation + defiance + len(self.history)

 if total_rounds % 400 == 0 or total_rounds <= 400:
 cooperation_prob = math.sin(math.radians(45))  # 45 degree angle
 else:
 cooperation_prob = 1 - cooperation / total_rounds

 action = Action.C if self._random.random() < cooperation_prob else Action.D
 return action
