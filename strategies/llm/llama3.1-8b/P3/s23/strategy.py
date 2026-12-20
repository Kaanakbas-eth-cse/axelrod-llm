import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        """
        Implement the iterated prisoner's dilemma strategy.

        Args:
            opponent (ax.Player): The opponent's strategy.

        Returns:
            ax.Action: The chosen action, either C (cooperate) or D (defect).
        """
        # Check if the opponent cooperated in the last 10 rounds
        recent_cooperation = any(action == ax.Action.C for action in opponent.history[-10:])

        # Check if the opponent defected in the last 10 rounds
        recent_defection = any(action == ax.Action.D for action in opponent.history[-10:])

        # With low probability, flip the action to be different from what the opponent played last
        if self._random.random() < 0.05:
            action = ax.Action.C if opponent.history[-1] == ax.Action.D else ax.Action.D
        # Cooperate if the opponent cooperated recently or if the opponent has not defected recently
        elif recent_cooperation or not recent_defection:
            action = ax.Action.C
        # Defect otherwise
        else:
            action = ax.Action.D

        return action
