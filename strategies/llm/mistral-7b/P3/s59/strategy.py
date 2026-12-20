from axelrod import Player, Action
import math, random, copy

class LLMStrategy(Player):
    name = "LLM"

    def strategy(self, opponent):
        history = self.history + opponent.history
        long_term_cooperation = len(filter(lambda x: x == Action.C, history)) / len(history)

        # Cooperate if the long-term cooperation rate is above a certain threshold
        cooperation_threshold = 0.8
        if long_term_cooperation > cooperation_threshold:
            return Action.C

        # Randomly choose between cooperation and defection with equal probability
        if random.random() < 0.5:
            return Action.C
        else:
            return Action.D
