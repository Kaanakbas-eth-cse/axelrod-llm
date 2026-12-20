from axelrod import Player, Action
import random, math

class LLMStrategy(Player):

    name = "RandomCooperator"
    version = "1.0"

    def strategy(self, opponent):
        cooperate_percentage = 0.8  # Cooperate most of the time
        history_length = 200  # assuming the tournament lasts 200 rounds

        self_history = self.history[-history_length:]
        opponent_history = opponent.history[-history_length:]

        cooperation_count = sum(action == Action.C for action in self_history)
        opponent_cooperation_count = sum(action == Action.C for action in opponent_history)

        if self._random.random() < cooperate_percentage or opponent_cooperation_count < cooperation_count:
            return Action.C
        else:
            return Action.D
