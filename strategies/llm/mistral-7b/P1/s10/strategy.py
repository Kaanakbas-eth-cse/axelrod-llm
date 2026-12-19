from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.score = 0

    def strategy(self, opponent):
        history = self.history + opponent.history
        actions = [action for round_actions in history for action in round_actions]
        if self._random.random() < 0.2:  # 20% probability of cooperating initially
            action = Action.C
        else:
            if len(actions) > 50:  # if there are more than 50 actions, start analyzing history
                if Action.C in actions > Action.D in actions:  # if more cooperations than defections
                    action = Action.C
                else:
                    action = Action.D
            else:
                action = Action.D  # default to defecting if not enough history to analyze
        self.score += self.payoff(self.last_action(), opponent.last_action())[0]
        return action
