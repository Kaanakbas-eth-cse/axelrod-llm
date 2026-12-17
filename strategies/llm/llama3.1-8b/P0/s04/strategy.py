import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        my_history = self.history[1:]  # since history[0] is always C
        opponent_history = opponent.history[1:]

        # if we've never played before, we cooperate
        if len(my_history) == 0:
            return ax.Action.C

        # Tit-for-Tat: mirror the opponent's last move
        if len(opponent_history) > 1 and opponent_history[-1] == ax.Action.C:
            return ax.Action.C
        elif len(opponent_history) > 0 and opponent_history[-1] == ax.Action.D:
            return ax.Action.D

        # randomize between C and D
        return ax.Action.C if self._random.random() < 0.5 else ax.Action.D
