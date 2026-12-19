import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
  def strategy(self, opponent):
    if len(opponent.history) < 5:
      return axelrod.Action.C
    recent_cooperations = sum(1 for a in opponent.history[-5:] if a == axelrod.Action.C)
    return axelrod.Action.C if recent_cooperations >= 3 else axelrod.Action.D
