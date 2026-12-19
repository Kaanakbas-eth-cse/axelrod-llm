from axelrod import Action, Player

class LLMStrategy(Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return Action.C
        return Action(self.history[-1] == Action.C and opponent.history[-1] == Action.C)
