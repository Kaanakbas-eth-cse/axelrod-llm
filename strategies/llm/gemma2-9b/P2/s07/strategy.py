from axelrod import Action, Player

class LLMStrategy(Player):
    def __init__(self):
        super().__init__()
  
    def strategy(self, opponent):
        if len(self.history) == 0 and len(opponent.history) == 0:
            return Action.C
        for i in range(min(len(self.history), len(opponent.history))):
            if self.history[i] == Action.D or opponent.history[i] == Action.D:
                return Action.D
        return Action.C
