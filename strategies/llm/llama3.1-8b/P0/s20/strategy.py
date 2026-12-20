import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        """
        Returns the player's chosen action, either C (cooperate) or D (defect).

        This strategy switches between cooperation and defection randomly based
        on the opponent's last action.
        """
        if len(opponent.history) == 0:
            # If the opponent has not played before, play C with probability 0.5
            return ax.Action.C if self._random.random() < 0.5 else ax.Action.D

        last_opponent_action = opponent.history[-1]
        if last_opponent_action == ax.Action.C:
            # If the opponent played C last time, play D with probability 0.75
            return ax.Action.D if self._random.random() < 0.75 else ax.Action.C
        else:
            # If the opponent played D last time, play C with probability 0.75
            return ax.Action.C if self._random.random() < 0.75 else ax.Action.D
