import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If this is the first move, cooperate
        if len(self.history) == 0:
            return axelrod.Action.C

        # Observe opponent's last move
        opponent_last_move = opponent.history[-1]

        # If opponent defected last round, defect this round
        if opponent_last_move == axelrod.Action.D:
            return axelrod.Action.D

        # If opponent cooperated last round, cooperate this round
        if opponent_last_move == axelrod.Action.C:
            # However, with a small probability forgive a previous defection
            if self._random.random() < 0.1 and self.history[-1] == axelrod.Action.D:
                return axelrod.Action.C
            return axelrod.Action.C
