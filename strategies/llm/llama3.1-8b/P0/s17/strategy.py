import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        """
        Returns C (cooperate) or D (defect) based on the opponent's last move
        and the player's history.
        """
        # Unconditional defection with 20% chance
        if self._random.random() < 0.2:
            return ax.Action.D

        # Mirrors opponent's last move if it exists
        if opponent.history:
            return opponent.history[-1]
        # Otherwise, cooperate
        return ax.Action.C
