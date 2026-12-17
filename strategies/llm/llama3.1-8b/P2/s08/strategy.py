import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if len(opponent.history) < 2:
            return ax.Action.C
        else:
            recent_rounds = opponent.history[-2:]
            if recent_rounds == [ax.Action.C, ax.Action.C]:
                return ax.Action.C
            else:
                return ax.Action.D
