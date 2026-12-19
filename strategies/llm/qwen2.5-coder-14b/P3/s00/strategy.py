import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.coop_rate = 0.5  # Initial cooperation rate guess
        self.rounds = 0

    def strategy(self, opponent):
        if self.rounds == 0:
            # Start by cooperating
            self.rounds += 1
            return axelrod.Action.C

        # Update cooperation rate based on opponent's history
        if opponent.history:
            recent_coops = sum(1 for a in opponent.history[-10:] if a == axelrod.Action.C)
            self.coop_rate = recent_coops / 10

        # Randomly choose an action based on the cooperation rate
        if self._random.random() < self.coop_rate:
            action = axelrod.Action.C
        else:
            action = axelrod.Action.D

        # Introduce a small probability of action flip
        if self._random.random() < 0.05:
            action = action.flip()

        self.rounds += 1
        return action
