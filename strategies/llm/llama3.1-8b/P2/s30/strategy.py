import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Check if opponent has cooperated in the previous two rounds
        opponent_history = opponent.history[-2:]
        if opponent_history == [axelrod.Action.C, axelrod.Action.C]:
            # If opponent has cooperated twice in a row, cooperate
            return axelrod.Action.C
        # If not, randomly choose an action (with a slight bias towards cooperation)
        return axelrod.Action.C if self._random.random() < 0.51 else axelrod.Action.D
