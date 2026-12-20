import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.cooperation_rate = 0.8  # Probability of cooperating if opponent cooperated last time
        self.exploration_rate = 0.05  # Probability of randomly choosing an action

    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Cooperate on the first move

        # Determine the probability of cooperation based on the opponent's last action
        if opponent.history[-1] == axelrod.Action.C:
            coop_prob = self.cooperation_rate
        else:
            coop_prob = 1 - self.cooperation_rate

        # Add exploration factor
        if self._random.random() < self.exploration_rate:
            return self._random.choice([axelrod.Action.C, axelrod.Action.D])

        # Choose action based on calculated probability
        if self._random.random() < coop_prob:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
