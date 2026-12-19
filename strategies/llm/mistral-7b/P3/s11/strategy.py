from axelrod import Action, Player, Game
import random
import math

class LLMStrategy(Player):

    def __init__(self, determinism=0):
        super().__init__(determinism=determinism)

    def strategy(self, opponent):
        self_history = self.history[0]
        opponent_history = opponent.history[0]

        if (len(self_history) >= 200 and len(opponent_history) >= 200):
            self_score = sum(self_history[-200:])
            opponent_score = sum(opponent_history[-200:])

            if self_score > opponent_score:
                return Action.C
            elif self_score < opponent_score:
                return Action.D

        # Randomly choose action if there isn't enough history to analyze
        if random.random() < 0.05:
            return Action.C if random.random() < 0.5 else Action.D
        else:
            return self._random_action()

    def _random_action(self):
        return Action.C if random.random() < 0.5 else Action.D
