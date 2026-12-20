from axelrod import Player, Action

class LLMStrategy(Player):
    name = "LLM Strategy"

    def strategy(self, opponent):
        history = self.history + opponent.history
        cooperative_moves = history.count(Action.C)
        if len(history) <= 5 or (4 < len(history) and cooperative_moves / len(history) > 0.6):
            return Action.C
        return Action.D
