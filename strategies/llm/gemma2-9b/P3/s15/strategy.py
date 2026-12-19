from axelrod import Action, Player

class LLMStrategy(Player):
  def strategy(self, opponent):
    if len(self.history) == 0 or len(opponent.history) == 0:
      return Action.C 
    last_my_action = self.history[-1]
    last_opponent_action = opponent.history[-1]
    if last_opponent_action == Action.C and last_my_action == Action.C:
      return Action.C
    elif last_opponent_action == Action.D and last_my_action == Action.C:
      return Action.D
    elif last_opponent_action == Action.C and last_my_action == Action.D:
      return Action.C
    elif last_opponent_action == Action.D and last_my_action == Action.D:
      return Action.D
    else:
      return Action(self._random.random() < 0.05)
