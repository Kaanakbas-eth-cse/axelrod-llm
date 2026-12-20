import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if opponent.history and all(a == axelrod.Action.D for a in opponent.history):
            # If opponent has always defected, always defect
            return axelrod.Action.D
        elif len(opponent.history) == 1:
            # If opponent's history is only one move, cooperate
            return axelrod.Action.C
        elif len(self.history) >= 5:
            # After 5 rounds, switch to the last action of opponent
            return opponent.history[-1]
        else:
            # If opponent has always cooperated, cooperate
            return axelrod.Action.C if opponent.history and all(a == axelrod.Action.C for a in opponent.history) else random.choice([axelrod.Action.C, axelrod.Action.D])
