import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return ax.Action.C  # Start by cooperating

        if len(opponent.history) > 1 and opponent.history[-2] == ax.Action.D and opponent.history[-1] == ax.Action.D:
            return ax.Action.D  # If opponent defected twice in a row, defect

        if len(opponent.history) > 10 and sum([1 for a in opponent.history[-10:] if a == ax.Action.D]) > 5:
            return ax.Action.D  # If opponent defected more than 5 times in the last 10 rounds, defect

        if self.history[-1] == ax.Action.D and len(opponent.history) > 10:
            return ax.Action.C  # If self defected last round and opponent cooperated more than 5 times in the last 10 rounds, cooperate

        return ax.Action.C  # Default to cooperate
