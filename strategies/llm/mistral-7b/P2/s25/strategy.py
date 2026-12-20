from axelrod import Action, Player

class LLMStrategy(Player):
    name = "LLMStrategy"

    def strategy(self, opponent):
        history = self.history + opponent.history
        if len(history) > 1:
            return history[-1][-1]  # return opponent's last move
        else:
            return Action.C  # return cooperation on the first move
