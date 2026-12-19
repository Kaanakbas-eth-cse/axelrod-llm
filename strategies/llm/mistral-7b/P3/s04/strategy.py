from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        history_length = min(200, len(self.history) + len(opponent.history))
        cooperate_count = sum(action == Action.C for action in self.history[-history_length:])
        opponent_cooperate_count = sum(action == Action.C for action in opponent.history[-history_length:])

        def payoff(action, opp_action):
            if action == opp_action == Action.C:
                return 3, 3
            elif action == Action.C and opp_action == Action.D:
                return 0, 5
            elif action == Action.D and opp_action == Action.C:
                return 5, 0
            else:
                return 1, 1

        self_payoff, opponent_payoff = payoff(Action.C, Action.C) if cooperate_count + opponent_cooperate_count > history_length // 2 else payoff(Action.D, Action.D)

        if random.random() < math.exp((opponent_payoff - self_payoff) / 4):
            return Action.C
        else:
            return Action.D
