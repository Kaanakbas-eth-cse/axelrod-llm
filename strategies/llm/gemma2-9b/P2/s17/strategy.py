import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
  def strategy(self, opponent):
    if len(opponent.history) == 0:
      return axelrod.Action.C
    opponent_cooperation = sum(1 for action in opponent.history if action == axelrod.Action.C)
    if opponent_cooperation / len(opponent.history) >= 0.8:
      return axelrod.Action.C
    else:
      return axelrod.Action.D
