from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):
    name = "LLM Strategy"
    version = "1.0"

    def strategy(self, opponent):
        history = self.history + opponent.history
        cooperation_count = sum(1 for action in history if action == Action.C)
        random_number = self._random.random()

        if cooperation_count > len(history) // 2:
            # Cooperate more often if previous actions were more cooperative
            if random_number < 0.5:
                return Action.C
            else:
                return Action.D
        else:
            # Defect more often if previous actions were more defective
            if random_number > 0.5:
                return Action.C
            else:
                return Action.D
