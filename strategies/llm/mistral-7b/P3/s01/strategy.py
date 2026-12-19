from axelrod import Action, Player
import math, random

class LLMStrategy(Player):

    def strategy(self, opponent):
        # Randomly cooperate or defect based on the Tit-for-Tat strategy with a twist
        if self._random.random() < 0.95:
            return Action.C
        else:
            past_opponent_actions = opponent.history[-100:]
            if any(action == Action.D for action in past_opponent_actions):
                return Action.D
            else:
                return Action.C
