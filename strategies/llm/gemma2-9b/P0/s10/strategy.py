from axelrod import Player, Action

class LLMStrategy(Player):
    def __init__(self):
        super().__init__()

    def strategy(self, opponent):
        if len(self.history) == 0:
            return Action.C
        if opponent.history[-1] == Action.C:
            return Action.C
        else:
            return Action.D if self._random.random() < 0.1 else Action.C
