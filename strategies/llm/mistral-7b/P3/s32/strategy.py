from axelrod import Action, Player
import random
import math

class LLMStrategy(Player):

    name = "LLM Strategy"

    def strategy(self, opponent):
        history = self.history + opponent.history
        action_count = len(history)

        if action_count == 0:
            return Action.C

        recent_actions = history[-100:]  # consider the last 100 actions
        cooperate_count = sum(action == Action.C for action in recent_actions)

        if cooperate_count > action_count//2:
            return Action.C
        else:
            return Action.D
