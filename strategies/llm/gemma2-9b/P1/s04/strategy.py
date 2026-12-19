from axelrod import Action, Player

class LLMStrategy(Player):
  def strategy(self, opponent):
    if any(opp for opp in opponent.history):
      return Action.D
    return Action.C
