from axelrod import Player, Action
import math, random

class LLMStrategy(Player):
    def strategy(self, opponent):
        my_actions, opponent_actions = self.history, opponent.history
        my_coop_count, opponent_coop_count = sum([1 for a in my_actions if a == Action.C]), sum([1 for a in opponent_actions if a == Action.C])

        # Cooperate more if opponent has cooperated more and less if opponent has defected more
        cooperate_probability = math.exp(2 * (opponent_coop_count - my_coop_count)) / (1 + math.exp(2 * (opponent_coop_count - my_coop_count)))

        # Use the random generator provided by Axelrod
        return Action.C if self._random.random() < cooperate_probability else Action.D
