from axelrod import Action, Player

class LLMStrategy(Player):

    name = "LLM Strategy"
    version = "1.0"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))
        cooperate_count = sum(1 for turn in self.history[-history_length:] if turn == Action.C)
        opponent_cooperate_count = sum(1 for turn in opponent.history[-history_length:] if turn == Action.C)

        # Cooperate more often if the opponent has cooperated more often
        if opponent_cooperate_count > cooperate_count:
            return Action.C

        # Otherwise, defect if the opponent has cooperated the same amount or less than us
        if opponent_cooperate_count <= cooperate_count:
            return Action.D
