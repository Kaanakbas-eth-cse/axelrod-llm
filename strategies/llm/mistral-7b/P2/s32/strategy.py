from axelrod import Player, Action

class LLMStrategy(Player):
    def __init__(self, id, conf):
        super().__init__(id=id, name="LLMStrategy")

    def strategy(self, opponent):
        def cooperate(history):
            return Action.C if sum(1 for action in history if action == Action.C) > sum(1 for action in history if action == Action.D) else Action.D
        threshold = len(self.history) // 200 * 10  # adjusting for rounding
        if len(self.history) >= threshold:
            return cooperate(self.history)
        return cooperate(self.history[-200:])
