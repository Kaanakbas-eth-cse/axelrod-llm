import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # Check for opponent's previous move
        if len(opponent.history) < 2:
            # If opponent has only one move, play tit-for-tat
            return self.history[-1] if self.history else ax.Action.C

        # If opponent has two moves, check their last move
        last_opponent_move = opponent.history[-1]

        # If opponent defected on the last move, play C on the next move
        if last_opponent_move == ax.Action.D:
            return ax.Action.C

        # If opponent cooperated on the last move, play D on the next move
        return ax.Action.D if self.history[-1] == ax.Action.C else ax.Action.C
