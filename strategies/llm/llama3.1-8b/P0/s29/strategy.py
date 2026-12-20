import axelrod as ax

class LLMStrategy(ax.Player):
    """
    A strategy for the iterated prisoner's dilemma that mixes cooperation and
    defection based on the opponent's past actions.
    """
    def strategy(self, opponent):
        # Get history of opponent's past actions
        opponent_history = opponent.history

        # Get the length of the opponent's history
        history_length = len(opponent_history)

        # If the opponent has never cooperated, defect
        if history_length == 0 or opponent_history[-1] == ax.Action.D:
            return ax.Action.D

        # If the opponent has only cooperated with you, cooperate
        if history_length == 1 and opponent_history[-1] == ax.Action.C:
            return ax.Action.C

        # If the opponent has cooperated in the past, cooperate with probability
        # based on the number of past defections
        if opponent_history.count(ax.Action.D) > 1:
            return ax.Action.C if self._random.random() < 0.7 else ax.Action.D
        else:
            return ax.Action.C

        # If the opponent has defected in the past, defect
        return ax.Action.D
