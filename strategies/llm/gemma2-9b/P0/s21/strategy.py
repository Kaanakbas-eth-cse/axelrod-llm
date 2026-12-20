from axelrod import Player, Action

class LLMStrategy(Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return Action.C
        return Action(self.history[-1] == opponent.history[-1])
