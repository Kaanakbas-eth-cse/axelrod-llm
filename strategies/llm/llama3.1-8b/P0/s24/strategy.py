import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # Check if we have interacted before
        if opponent.history:
            last_opponent_move = opponent.history[-1]
            # If the opponent defected last turn, mirror their move
            if last_opponent_move == ax.Action.D:
                return ax.Action.D
            # If the opponent cooperated last turn, cooperate with a small probability
            else:
                return ax.Action.C if self._random.random() < 0.2 else ax.Action.D
        # If we have not interacted before, cooperate
        else:
            return ax.Action.C
