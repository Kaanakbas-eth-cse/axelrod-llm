from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):

    name = "LLM Strategy"

    def strategy(self, opponent):
        self.history = self.history or []
        opponent_history = opponent.history or []

        # Check if the opponent is a copy of the strategy
        if len(opponent_history) > 50 and opponent_history[:50] == self.history[:50]:
            return Action.C

        # If more than 50% of recent actions are cooperative, cooperate
        if sum(1 for action in self.history[-50:] if action == Action.C) > 25:
            return Action.C

        # If the opponent's most recent action was cooperative and the probability of randomness is low, cooperate
        if opponent_history[-1] == Action.C and self._random.random() < 0.2:
            return Action.C

        # Otherwise defect
        return Action.D
