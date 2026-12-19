import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
  def strategy(self, opponent):
    if len(self.history) == 0 or len(opponent.history) == 0:
      return axelrod.Action.C
    
    previous_action = opponent.history[-1]
    if previous_action == axelrod.Action.C:
      return axelrod.Action.C
    else:
      return axelrod.Action.D if self._random.random() < 0.1 else axelrod.Action.C
