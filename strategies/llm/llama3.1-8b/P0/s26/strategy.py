import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if not self.history:
            return ax.Action.C
        else:
            last_opponent = opponent.history[-1]
            if last_opponent == ax.Action.C:
                return ax.Action.C
            elif last_opponent == ax.Action.D and len(opponent.history) > 1 and opponent.history[-2] == ax.Action.C:
                return ax.Action.D
            else:
                return ax.Action.C
