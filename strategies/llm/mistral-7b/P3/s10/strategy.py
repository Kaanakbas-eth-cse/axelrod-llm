from axelrod import Player, Action, History
import random, math

class LLMStrategy(Player):

    def strategy(self, opponent):
        # Randomly choose between cooperation and defection based on the history of actions
        if len(self.history) >= 200:
            cooperation_count = sum(1 for _ in self.history if self.history[-1] == Action.C)
            opponent_cooperation_count = sum(1 for _ in opponent.history if opponent.history[-1] == Action.C)
            random_point = self._random.random()
            cooperation_probability = 3 * (cooperation_count / len(self.history)) + \
                                       3 * (opponent_cooperation_count / len(opponent.history)) - 10
            return Action.C if cooperation_probability > random_point else Action.D
        else:
            # If history length is less than 200, return random action
            return Action(self._random.random() < 0.5)
