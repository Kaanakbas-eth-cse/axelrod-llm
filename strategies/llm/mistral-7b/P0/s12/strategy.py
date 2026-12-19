from axelrod import Action, Player

class LLMStrategy(Player):
    name = "TFT"
    version = "1.0"

    def strategy(self, opponent):
        if not self.history or len(self.history) == 1:
            return Action.C

        last_action = self.history[-1] if self.history else None
        return opponent.history[-1] if opponent.history else None or last_action
