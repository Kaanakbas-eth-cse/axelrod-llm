from axelrod import Action, Player

class LLMStrategy(Player):
    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        # Cooperate in the first few rounds, then adjust cooperation based on the opponent's history
        cooperation_threshold = 30
        self_cooperation = cooperation_threshold
        opponent_cooperation = cooperation_threshold

        for action in self.history[-cooperation_threshold:][::-1]:
            if action == Action.C:
                self_cooperation += 1
            else:
                self_cooperation -= 1

        for action in opponent.history[-cooperation_threshold:][::-1]:
            if action == Action.C:
                opponent_cooperation += 1
            else:
                opponent_cooperation -= 1

        # If the opponent has cooperated more, we will cooperate more
        if opponent_cooperation > self_cooperation:
            return Action.C

        # If the opponent has defected more, we will defect more
        if self_cooperation > opponent_cooperation:
            return Action.D

        # If the number of times we've cooperated and defected is equal, we will cooperate
        return Action.C
