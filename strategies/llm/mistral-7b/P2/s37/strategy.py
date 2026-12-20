from axelrod import Player, Action

class LLMStrategy(Player):

    name = "LLM_Corrected"
    version = "1.0"

    def strategy(self, opponent):
        self.history.append((self.action, opponent.action))

        # Check if the opponent is a copy of your own strategy (self)
        if any(opponent.name == x for x in [self.name, self.name + '_XX']):
            # Cooperate with a copy of yourself to encourage cooperation
            return Action.C

        # If not a copy, analyze the history to favor cooperation
        cooperative_ratio = sum(1 for action in self.history if action == (Action.C, Action.C)) / len(self.history)

        # Cooperate if the history shows a tendency towards cooperation
        if cooperative_ratio > 0.6:
            return Action.C

        # Otherwise, defect to encourage the opponent to cooperate
        return Action.D
