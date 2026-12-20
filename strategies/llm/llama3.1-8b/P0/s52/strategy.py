import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # Track the opponent's last action
        opponent_last_action = opponent.history[-1] if opponent.history else None

        # If the opponent defected in the last round, defect in this round
        if opponent_last_action == ax.Action.D:
            return ax.Action.D

        # If we defected in the last round and the opponent cooperated, defect in this round
        if self.history and self.history[-1] == ax.Action.D:
            return ax.Action.D

        # With 20% probability, defect in this round to introduce randomness
        if self._random.random() < 0.2:
            return ax.Action.D

        # Cooperate in all other cases
        return ax.Action.C
