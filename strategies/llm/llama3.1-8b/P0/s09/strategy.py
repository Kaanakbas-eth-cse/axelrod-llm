import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            # If we haven't played before, cooperate
            return ax.Action.C
        else:
            # Check last move of opponent
            last_opponent_move = opponent.history[-1]
            if last_opponent_move == ax.Action.C:
                # If opponent cooperated last round, cooperate this round
                return ax.Action.C
            else:
                # If opponent defected last round, defect this round with probability 0.5
                return ax.Action.D if self._random.random() < 0.5 else ax.Action.C
