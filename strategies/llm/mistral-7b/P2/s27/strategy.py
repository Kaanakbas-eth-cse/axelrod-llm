from axelrod import Action, Player
import random

class LLMStrategy(Player):
    name = "LLM Corrected"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))

        if history_length == 0:
            return Action.C

        cooperative_moves = sum(1 for h in (self.history[-history_length:] + opponent.history[-history_length:]) if h == Action.C)
        random_decision = self._random.random()

        if cooperative_moves > history_length / 2:
            if random_decision < 0.3:
                return Action.D
        elif cooperative_moves == history_length:
            return Action.C
        else:
            if random_decision > 0.7:
                return Action.C

        return Action.D
