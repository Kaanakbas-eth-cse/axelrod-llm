import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        """
        Decide whether to cooperate (C) or defect (D) given the opponent's actions.
        """
        # If opponent has always cooperated, defect with probability 0.8
        if all(action == ax.Action.C for action in opponent.history):
            return ax.Action.D if self._random.random() < 0.8 else ax.Action.C
        # If opponent has defected, cooperate with probability 0.7
        elif any(action == ax.Action.D for action in opponent.history):
            return ax.Action.C if self._random.random() < 0.7 else ax.Action.D
        # Otherwise, cooperate with probability 0.5
        else:
            return ax.Action.C if self._random.random() < 0.5 else ax.Action.D
