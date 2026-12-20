from axelrod import Player, Action
import random, math

class LLMStrategy(Player):
    name = "LLM"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))

        def cooperative_ratio(player):
            return sum(1 for action in player.history[-history_length:] if action == Action.C) / history_length

        my_coop_ratio = cooperative_ratio(self)
        opp_coop_ratio = cooperative_ratio(opponent)

        # Cooperate if both players are mostly cooperative
        if my_coop_ratio > 0.6 and opp_coop_ratio > 0.6:
            return Action.C

        # If opponent has defected more than cooperated recently, defect
        if opp_coop_ratio < 0.4:
            return Action.D

        # Otherwise, flip a coin
        if self._random.random() < 0.5:
            return Action.C
        else:
            return Action.D
