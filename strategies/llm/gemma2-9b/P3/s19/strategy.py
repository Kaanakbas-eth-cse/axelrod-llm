import axelrod
import math
import random

class LLMStrategy(axelrod.Player):
  def __init__(self):
    super().__init__()
    self.opp_coops = 0

  def strategy(self, opponent):
    if len(self.history) == 0 or len(opponent.history) == 0:
      return axelrod.Action.C 
    if self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.C:
      return axelrod.Action.C
    else:
      return axelrod.Action.D
