import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # If opponent has defected, try to exploit them by defecting
        if any(action == ax.Action.D for action in opponent.history[-10:]):
            return ax.Action.D
        # If opponent has cooperated, try to maintain the cooperative relationship
        elif any(action == ax.Action.C for action in opponent.history[-10:]):
            return ax.Action.C
        # If opponent has alternated between cooperation and defection, try to defect
        elif len(opponent.history[-10:]) >= 5 and len(set(opponent.history[-10:])) == 2:
            return ax.Action.D
        # If the opponent has played less than 10 rounds, try to cooperate
        elif len(opponent.history) < 10:
            return ax.Action.C
        # Otherwise, cooperate with a small probability
        else:
            return ax.Action.C if random.random() < 0.05 else ax.Action.D
