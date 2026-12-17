import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        my_history = self.history[1:]
        opponent_history = opponent.history[1:]

        if not my_history or not opponent_history:
            return ax.Action.C  # Start with cooperate

        my_last_move = my_history[-1]
        opponent_last_move = opponent_history[-1]

        # If the opponent defected last time, mirror their last move
        if opponent_last_move == ax.Action.D:
            return opponent_last_move
        else:
            # Otherwise, cooperate
            return ax.Action.C
