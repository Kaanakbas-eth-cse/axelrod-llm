import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent has a longer history, use it for decision making
        if len(opponent.history) > len(self.history):
            # Check for the opponent's last action
            opponent_last_action = opponent.history[-1]
            # If the opponent has a higher probability of making a mistake, cooperate
            if self._random.random() < 0.05:
                return axelrod.Action.C if opponent_last_action == axelrod.Action.D else axelrod.Action.D
            else:
                return axelrod.Action.C
        else:
            # If the opponent has a longer history or if it's the first round, cooperate
            return axelrod.Action.C
