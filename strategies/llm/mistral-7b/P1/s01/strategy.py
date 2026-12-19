from axelrod import Player, Action
import math, random

class LLMStrategy(Player):
    def __init__(self, id):
        super().__init__(id)
        self.score = 0

    def strategy(self, opponent):
        self.score += math.floor(self._random.random() * 4)
        for i in range(200):
            if (self.score + opponent.wins - opponent.losses) > 800 and self._random.random() < 0.2:
                self.score -= 1
            action = Action.C if self.score <= 800 else Action.D
            self.history.append(action)
            yield action
