from axelrod import Player, Action

class LLMStrategy(Player):
    def strategy(self, opponent):
        if len(self.history) == 0 or len(opponent.history) == 0:
            return Action.C
        my_last_action = self.history[-1]
        opponent_last_action = opponent.history[-1]
        if my_last_action == Action.C and opponent_last_action == Action.D:
            return Action.D
        return Action.C
