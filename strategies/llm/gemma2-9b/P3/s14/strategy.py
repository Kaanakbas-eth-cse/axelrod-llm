from axelrod import Action, Player

class LLMStrategy(Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return Action.C
        previous_action = self.history[-1]
        opponent_last_action = opponent.history[-1]
        if previous_action == opponent_last_action:
            return Action.C
        else:
            return Action.D if self._random.random() < 0.05 else Action.C
