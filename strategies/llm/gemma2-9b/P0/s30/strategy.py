from axelrod import Action, Player
import math

class LLMStrategy(Player):
  def __init__(self):
    super().__init__()
    self.p = 0.1  # Probability of random defection

  def strategy(self, opponent):
    if len(self.history) == 0:
      return Action.C
    if self._random.random() < self.p:
      return Action.D
    return Action(opponent.history[-1])
