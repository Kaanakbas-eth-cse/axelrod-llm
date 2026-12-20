import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        """
        Choose the next action given the opponent's past actions.

        :param opponent: axelrod.Player
        :return: axelrod.Action
        """
        # If opponent has always cooperated, I cooperate too.
        if len(opponent.history) >= 2 and all(a == ax.Action.C for a in opponent.history[-2:]):
            return ax.Action.C

        # If opponent has ever defected, I always defect.
        if any(a == ax.Action.D for a in opponent.history):
            return ax.Action.D

        # Otherwise, I cooperate with a 50% chance.
        return ax.Action.C if self._random.random() < 0.5 else ax.Action.D
