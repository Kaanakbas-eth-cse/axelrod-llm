import axelrod as ax

class LLMStrategy(ax.Player):
    def __init__(self):
        super().__init__()
        self.my_history = []

    def strategy(self, opponent):
        if not self.my_history:
            return ax.Action.C

        def get_win_rate(actions):
            if len(actions) < 5:
                return 0
            return (actions[-5:].count(ax.Action.C) - actions[-5:].count(ax.Action.D)) / len(actions[-5:])

        my_win_rate = get_win_rate(self.my_history)
        opponent_win_rate = get_win_rate(opponent.history)
        opponent_c_count = opponent.history.count(ax.Action.C)
        opponent_d_count = opponent.history.count(ax.Action.D)

        if len(self.my_history) > len(opponent.history):
            my_c_count = self.my_history.count(ax.Action.C)
            my_d_count = self.my_history.count(ax.Action.D)
        else:
            my_c_count = len(self.my_history) * 3 // 5
            my_d_count = len(self.my_history) - my_c_count

        if len(self.my_history) >= 10 and my_win_rate > 0.7:
            return ax.Action.D
        elif len(self.my_history) >= 10 and my_win_rate < 0.3:
            return ax.Action.C
        elif len(self.my_history) >= 10 and my_win_rate > 0.6:
            return ax.Action.C
        elif len(self.my_history) >= 5 and my_c_count > 10:
            return ax.Action.C
        elif len(self.my_history) >= 5 and my_d_count > 10:
            return ax.Action.D
        elif len(self.my_history) >= 5 and opponent_win_rate < 0.3:
            return ax.Action.D
        elif len(self.my_history) >= 5 and opponent_win_rate > 0.7:
            return ax.Action.C
        elif len(self.my_history) >= 5 and opponent_c_count < 5:
            return ax.Action.D
        elif len(self.my_history) >= 5 and opponent_d_count < 5:
            return ax.Action.C
        else:
            return ax.Action.C if self._random.random() < 0.5 else ax.Action.D
