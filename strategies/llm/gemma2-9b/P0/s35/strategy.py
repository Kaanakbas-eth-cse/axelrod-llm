from axelrod import Player, Action

class LLMStrategy(Player):
    def strategy(self, opponent):
        if len(self.history) == 0 and len(opponent.history) == 0:
            return Action.C
        else:
            return Action.C if self._random.random() < 0.5 else Action.D
