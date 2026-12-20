import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            # If we've never interacted with this opponent before, cooperate
            return ax.Action.C
        else:
            # Look at the opponent's last move
            last_opponent_move = opponent.history[-1]
            if last_opponent_move == ax.Action.C:
                # If the opponent cooperated last time, we'll cooperate this time too
                return ax.Action.C
            elif last_opponent_move == ax.Action.D:
                # If the opponent defected last time, we'll defect this time too
                return ax.Action.D
