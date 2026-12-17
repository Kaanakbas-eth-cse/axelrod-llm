import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        my_history = self.history[len(opponent.history)]
        opp_history = opponent.history
        if len(my_history) > 1:  # ignore first round
            if opp_history[-2:] == ['D', 'D']:  # opponent defected twice in a row
                return axelrod.Action.C
            elif my_history[-2:] == ['D', 'D']:  # I defected twice in a row
                return axelrod.Action.C
            elif my_history[-1] == axelrod.Action.D and opp_history[-1] == axelrod.Action.D:
                return axelrod.Action.C
        if random.random() < 0.1:  # 10% chance of randomizing
            return axelrod.Action.random()
        return axelrod.Action.C
