from axelrod import Player, Action

class LLMStrategy(Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return Action.C
        if opponent.history[-1] == Action.C and len(self.history) > 1 and self.history[-1] == Action.D:
            return Action.C
        return opponent.history[-1]
