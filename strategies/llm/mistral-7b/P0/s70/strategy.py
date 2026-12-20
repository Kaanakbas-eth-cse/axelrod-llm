from axelrod import Action, Player

class LLMStrategy(Player):
    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        def random_decision(history):
            return Action.C if sum(1 for action in history[-50:] if action == Action.C) > sum(1 for action in history[-50:] if action == Action.D) else Action.D

        return random_decision(self.history + opponent.history)
