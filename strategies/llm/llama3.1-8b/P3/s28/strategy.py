import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Get the history of actions played by both players
        self_history = self.history
        opponent_history = opponent.history

        # Calculate the number of rounds where opponent cooperated
        coop_rounds = sum(1 for self_action, opponent_action in zip(self_history, opponent_history) if opponent_action == axelrod.Action.C)

        # Calculate the number of rounds where opponent defected
        deft_rounds = len(self_history) - coop_rounds

        # If opponent cooperated more often, cooperate with probability 0.7
        if coop_rounds > deft_rounds:
            return axelrod.Action.C if self._random.random() < 0.7 else axelrod.Action.D

        # If opponent defected more often, defect with probability 0.7
        elif deft_rounds > coop_rounds:
            return axelrod.Action.D if self._random.random() < 0.7 else axelrod.Action.C

        # If both players cooperated or defected equally often, randomly choose
        else:
            return axelrod.Action.C if self._random.random() < 0.5 else axelrod.Action.D
