import axelrod
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.cooperation_rate = 0.85  # Probability to cooperate based on opponent's history
        self.noise_threshold = 0.05  # Probability of action being flipped

    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C  # Cooperate initially

        # Calculate the opponent's true intended action, considering noise
        true_actions = [opponent.history[i] if random.random() > self.noise_threshold else opponent.history[i].flip() for i in range(len(opponent.history))]

        # Estimate the opponent's cooperation rate
        opponent_cooperation_rate = sum(1 for action in true_actions if action == axelrod.Action.C) / len(true_actions)

        # Decide action based on estimated cooperation rate and own strategy
        if random.random() < self.cooperation_rate * opponent_cooperation_rate:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
