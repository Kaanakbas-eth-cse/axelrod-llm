from axelrod import Action, Player

class LLMStrategy(Player):
    def strategy(self, opponent):
        return Action.C if self._random.random() < 0.8 else Action.D
