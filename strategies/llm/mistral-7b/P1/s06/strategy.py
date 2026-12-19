from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLMStrategyCorrected"
    version = "1.0"

    def strategy(self, opponent):
        self_history = self.history[-100:] if len(self.history) >= 100 else self.history
        opp_history = opponent.history[-100:] if len(opponent.history) >= 100 else opponent.history

        cooperation_count_self = sum(1 for action in self_history if action == Action.C)
        cooperation_count_opp = sum(1 for action in opp_history if action == Action.C)

        if cooperation_count_self > cooperation_count_opp:
            return Action.D
        elif cooperation_count_self < cooperation_count_opp:
            return Action.C
        else:
            return self._random.random() < 0.5 and Action.C or Action.D
