from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):
    name = "LLM Corrected"
    version = "1.0"

    def strategy(self, opponent):
        self_actions = self.history[-100:] if self.history else []
        opp_actions = opponent.history[-100:] if opponent.history else []

        cooperative_moves = sum([action == Action.C for action in (self_actions + opp_actions)])
        total_moves = len(self_actions + opp_actions)

        if total_moves == 0:
            return Action.C

        coop_ratio = cooperative_moves / total_moves
        if coop_ratio > 0.6:
            return Action.C

        return Action.D
