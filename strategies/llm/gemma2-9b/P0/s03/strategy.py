from axelrod import Action, Player, Strategy

class LLMStrategy(Strategy):
    def strategy(self, opponent):
        if len(self.history) == 0 or opponent.history[0] == Action.C:
            return Action.C
        else:
            return Action.D
