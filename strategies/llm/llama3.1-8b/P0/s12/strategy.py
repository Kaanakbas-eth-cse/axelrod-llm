import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # If the opponent has defected more times than cooperated recently,
        # defect to punish them.
        if len(opponent.history[-10:]) > 5:
            return ax.Action.D

        # If the opponent has cooperated more times than defected recently,
        # cooperate to encourage them.
        if len(opponent.history[-10:]) < 5:
            return ax.Action.C

        # Otherwise, cooperate with a probability based on the number of
        # cooperations in the opponent's recent history.
        return ax.Action.C if self._random.random() < (len(opponent.history[-10:]) / 10) else ax.Action.D
