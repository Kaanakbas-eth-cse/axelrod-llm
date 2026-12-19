from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        if self.history and len(self.history) > 300:
            past_self_actions = self.history[-300:]
            past_opponent_actions = opponent.history[-300:]
            cooperative_ratio = sum(1 for a1, a2 in zip(past_self_actions, past_opponent_actions) if a1 == Action.C and a2 == Action.C) / 300
            self_cooperates_ratio = sum(a == Action.C for a in past_self_actions) / 300

            if cooperative_ratio > 0.6:
                # If opponent cooperates more than 60% of the time, cooperate more
                if self_cooperates_ratio > 0.4:
                    return Action.C
                else:
                    # If I have cooperated less than 40% of the time, switch strategy
                    return Action.D

            elif self_cooperates_ratio > 0.6:
                # If I have cooperated more than 60% of the time, keep cooperating
                return Action.C

        # If there is not enough history to analyze, randomly decide between C and D
        return Action(random.randint(0, 1))
