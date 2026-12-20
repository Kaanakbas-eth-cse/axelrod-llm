import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            # If the opponent has not made any move yet, cooperate
            return ax.Action.C
        elif len(opponent.history) == 1:
            # If the opponent's first move is defect, defect on the next move
            if opponent.history[0] == ax.Action.D:
                return ax.Action.D
            else:
                return ax.Action.C
        else:
            # Calculate the ratio of cooperation in the opponent's history
            coops = sum(1 for action in opponent.history[:-1] if action == ax.Action.C)
            ratio = coops / (len(opponent.history) - 1)
            # Flip a random coin with probability based on the ratio
            return ax.Action.C if self._random.random() < ratio else ax.Action.D
