from axelrod import Action, Player

class LLMStrategy(Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return Action.C
        if any(x == Action.D for x in opponent.history):
            return Action.D
        if len(self.history) < 10:
            return Action.C
        return Action.C
