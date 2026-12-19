import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not opponent.history:  # If opponent has not moved yet, cooperate
            return axl.Action.C
        # Otherwise, copy the opponent's last move
        last_opponent_move = opponent.history[-1]
        # There's a 5% chance of defecting randomly
        if self._random.random() < 0.05:
            return axl.Action.D
        return last_opponent_move
