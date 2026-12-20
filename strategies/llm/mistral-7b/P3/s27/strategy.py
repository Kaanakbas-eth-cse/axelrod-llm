from typing import List
from itertools import chain
import random
from axelrod import Player, Action

class LLMStrategy(Player):
    """
    The LLM Strategy for the iterated Prisoner's Dilemma game.
    """

    name = "LLM Strategy"

    def strategy(self, opponent):
        """
        Returns 'C' for Cooperate and 'D' for Defect.
        """
        history = chain(self.history, opponent.history)
        cooperation_count = sum(1 for action in history if action == Action.C)

        def random_with_weight(l: List[float], action: Action):
            total = sum(l)
            return sum(prob for prob, a in zip(l, history[-200:]) if a == action) / total

        cooperate_prob = random_with_weight([0.95] * cooperation_count + [0.05] * (200 - cooperation_count), Action.C)
        defect_prob = 1 - cooperate_prob

        return Action.C if random.random() < cooperate_prob else Action.D
