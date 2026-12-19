import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        my_rounds = len(self.history)
        if my_rounds < 10:  # randomize in early rounds
            return ax.Action.C if self._random.random() < 0.7 else ax.Action.D
        else:  # cooperate in late rounds
            opponent_rounds = len(opponent.history)
            return ax.Action.C if opponent_rounds < 50 else ax.Action.D
