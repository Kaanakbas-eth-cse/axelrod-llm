from axelrod import Player, Action
import math, random, copy

class LLMStrategy(Player):
    name = "LLM Strategy"
    version = "1.0"

    def strategy(self, opponent):
        self_history = copy.deepcopy(self.history)
        opp_history = copy.deepcopy(opponent.history)
        if not self_history or len(self_history) <= 1:
            return Action.C  # First move, cooperate

        first_opp_defection = None
        for i in range(len(opp_history) - 1, 0, -1):
            if opp_history[i] == Action.D and first_opp_defection is None:
                first_opp_defection = i
                break

        if first_opp_defection is not None:
            # The opponent has ever defected before, so defect
            return Action.D

        # Cooperate if opponent has always cooperated in the past
        if all([opp_action == Action.C for opp_action in opp_history[-100:]]):
            return Action.C

        # Cooperate with a certain probability
        probability_to_cooperate = self._random.random()
        if probability_to_cooperate > 0.6:
            return Action.C

        # Defect if probability to cooperate is low or opponent has never played cooperatively
        return Action.D
