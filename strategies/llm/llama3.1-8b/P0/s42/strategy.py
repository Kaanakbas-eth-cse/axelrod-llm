import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # Get a random number between 0 and 1
        random_num = self._random.random()

        # If random number is less than 0.3, cooperate
        if random_num < 0.3:
            return ax.Action.C
        # Otherwise, defect
        else:
            return ax.Action.D
