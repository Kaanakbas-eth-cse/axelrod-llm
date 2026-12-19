import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.name = "LLMStrategy"
        self.strategy_name = "Mutual Cooperation with Adaptation"

    def strategy(self, opponent):
        # Start with cooperation
        if not self.history:
            return axelrod.Action.C

        # Calculate the proportion of times the opponent cooperated
        opponent_cooperation_rate = opponent.history.count(axelrod.Action.C) / len(opponent.history)

        # Cooperate if the opponent has cooperated more than 50% of the time
        if opponent_cooperation_rate > 0.5:
            return axelrod.Action.C
        else:
            # Otherwise, defect with a small probability to encourage cooperation
            if self._random.random() < 0.05:
                return axelrod.Action.D
            else:
                return axelrod.Action.C
