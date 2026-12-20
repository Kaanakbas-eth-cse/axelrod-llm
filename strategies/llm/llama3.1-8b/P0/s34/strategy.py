import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        history = self.history + [ax.Action.C, ax.Action.D]  # Add the last two actions
        last_opponent_action = opponent.history[-1] if opponent.history else None

        if last_opponent_action == ax.Action.D:  # If opponent defected last round
            # With probability 0.2, forgive and cooperate
            if self._random.random() < 0.2:
                return ax.Action.C
            # Otherwise, defect
            return ax.Action.D

        # If opponent cooperated last round or this is the first round
        # With probability 0.8, cooperate
        if self._random.random() < 0.8:
            return ax.Action.C
        # Otherwise, defect
        return ax.Action.D
