from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.cooperative_games = 0

    def strategy(self, opponent):
        past_actions = self.history + opponent.history
        own_actions = [action for action in past_actions if self.id == action[0]]
        other_actions = past_actions[:len(past_actions) - len(own_actions)]

        if len(own_actions) > 200:
            own_actions = own_actions[-200:]
        if len(other_actions) > 200:
            other_actions = other_actions[-200:]

        cooperative_games = sum(1 for action in own_actions if action[1] == Action.C)
        past_cooperative_rate = cooperative_games / len(own_actions) if len(own_actions) else 0
        past_opponent_cooperative_rate = sum(1 for action in other_actions if action[1] == Action.C) / len(other_actions)

        if past_opponent_cooperative_rate > 0.8 and past_cooperative_rate > 0.8:
            return Action.C
        elif past_opponent_cooperative_rate > 0.8:
            return Action.D
        elif past_cooperative_rate > 0.8:
            return Action.C
        else:
            return Action.D if random.random() < 0.2 else Action.C
