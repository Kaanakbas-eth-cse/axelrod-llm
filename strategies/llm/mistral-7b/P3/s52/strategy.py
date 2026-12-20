from axelrod import Action, Player
import random, math

class LLMStrategy(Player):

    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        self_history = [a for a in self.history if len(self.history) > a >= 0]
        opponent_history = [a for a in opponent.history if len(opponent.history) > a >= 0]

        if not self_history or not opponent_history:
            return Action.C

        num_previous_cooperation = sum(1 for _ in zip(self_history[-20:], opponent_history[-20:]) if _ == (Action.C, Action.C))

        if num_previous_cooperation / 20 > 0.7:
            return Action.D
        elif num_previous_cooperation / 20 < 0.3:
            return Action.C
        else:
            flip = self._random.random()
            return Action.D if flip < 0.05 else Action.C
