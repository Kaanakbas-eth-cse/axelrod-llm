import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if len(opponent.history) < 2:
            # If there's no history, cooperate
            return ax.Action.C
        else:
            # Adapt to opponent's last two actions
            if opponent.history[-1] == ax.Action.D:
                return ax.Action.D
            else:
                # Randomly decide between cooperation and defection
                if self._random.random() < 0.2:
                    return ax.Action.D
                else:
                    return ax.Action.C
