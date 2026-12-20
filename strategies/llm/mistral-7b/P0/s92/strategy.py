from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):
    def __init__(self, identifier=None):
        super().__init__(identifier)

    def strategy(self, opponent):
        self.actions = {Action.C: 0, Action.D: 0}
        self.opponent_actions = {Action.C: 0, Action.D: 0}
        for action in self.history:
            self.actions[action] += 1
        for action in opponent.history:
            self.opponent_actions[action] += 1

        payoffs = {(Action.C, Action.C): 3, (Action.C, Action.D): 0, (Action.D, Action.C): 5, (Action.D, Action.D): 1}
        score = 0

        for action1, count1 in self.actions.items():
            for action2, count2 in self.opponent_actions.items():
                score += payoffs[(action1, action2)] * count1 * count2

        if score == 0:  # avoid division by zero error
            avg_coop = sum(self.actions.values()) / len(self.history) if len(self.history) != 0 else 0
            avg_opponent_coop = sum(self.opponent_actions.values()) / len(opponent.history) if len(opponent.history) != 0 else 0
            probability_of_cooperation = min(self._random.random(), max(avg_coop, avg_opponent_coop))
            return Action.C if probability_of_cooperation > 0.5 else Action.D

        cooperation = (sum(self.actions.values()) + sum(self.opponent_actions.values())) / len(self.history)
        deviation = abs(sum(self.actions.values()) - sum(self.opponent_actions.values())) / len(self.history)
        if deviation > cooperation - 0.3333:  # 33.33% as a threshold for deviation
            return Action.D

        return Action.C
