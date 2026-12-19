import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If it's the first round or the opponent defects last round, defect
        if not self.history or opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        # Otherwise, copy the opponent's last move
        else:
            return opponent.history[-1]

    def mutate(self):
        # Mutate the strategy with a probability of 0.05
        return self._random.random() < 0.05

    def play(self, opponent):
        # Choose the strategy based on the history and mutate if needed
        action = self.strategy(opponent)
        if self.mutate():
            action = axelrod.Action.C if action == axelrod.Action.D else axelrod.Action.D
        self._record_move(action)
        return action
