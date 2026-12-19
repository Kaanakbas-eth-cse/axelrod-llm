import axelrod

class LLMStrategy(axelrod.Player):
    """
    This strategy employs a tit-for-tat approach with probabilistic forgiveness.
    It starts by cooperating and then mirrors the opponent's last move.
    Occasionally, it will defect randomly to prevent getting stuck in a loop.
    """

    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C
        
        # Mirror the opponent's last move
        last_opponent_move = opponent.history[-1]
        if last_opponent_move == axelrod.Action.C:
            return axelrod.Action.C
        
        # With a small probability, defect to avoid getting stuck in a loop
        if self._random.random() < 0.05:
            return axelrod.Action.D
        
        return axelrod.Action.C
