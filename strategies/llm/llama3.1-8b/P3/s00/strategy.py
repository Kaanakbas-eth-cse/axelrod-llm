import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # If the game is very short, just defect
        if len(opponent.history) < 2:
            return ax.Action.D

        # Count the number of times the opponent has cooperated and defected in the last two rounds
        coop_recent = opponent.history[-2:].count(ax.Action.C)
        defect_recent = opponent.history[-2:].count(ax.Action.D)

        # If the opponent cooperated recently, punish them by defecting
        if coop_recent > defect_recent:
            return ax.Action.D

        # If the opponent defected recently, retaliate by defecting
        if defect_recent > coop_recent:
            return ax.Action.D

        # Otherwise, cooperate with a probability
        prob_cooperate = 0.5
        if self._random.random() < prob_cooperate:
            return ax.Action.C
        else:
            return ax.Action.D

        # Handle the rare event of a flip in the opponent's action
        if opponent.history[-1] == ax.Action.C and self._random.random() < 0.05:
            return ax.Action.D
        elif opponent.history[-1] == ax.Action.D and self._random.random() < 0.05:
            return ax.Action.C
