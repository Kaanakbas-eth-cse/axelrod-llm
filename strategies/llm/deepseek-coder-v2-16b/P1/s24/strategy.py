import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Check if the opponent's last move is cooperative
        if opponent.history and opponent.history[-1] == axelrod.Action.C:
            # Cooperate if the opponent has been cooperative in the past
            if random.random() < 0.7:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        else:
            # Defect if the opponent has not been cooperative in the past
            return axelrod.Action.D
