from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.history_len = 200

    def strategy(self, opponent):
        cooperate_threshold = self._random.random() < 0.5

        if len(self.history) <= self.history_len and len(opponent.history) <= self.history_len:
            return Action.C if cooperate_threshold else Action.D
        else:
            self_coop_avg = sum([action == Action.C for action in self.history[-self.history_len:]] ) / self.history_len
            opp_coop_avg = sum([action == Action.C for action in opponent.history[-self.history_len:]] ) / self.history_len

            if self_coop_avg > opp_coop_avg:
                return Action.C if cooperate_threshold else Action.D
            elif self_coop_avg < opp_coop_avg:
                return Action.C if not cooperate_threshold else Action.D
            else:
                return Action.C if cooperate_threshold else Action.D
