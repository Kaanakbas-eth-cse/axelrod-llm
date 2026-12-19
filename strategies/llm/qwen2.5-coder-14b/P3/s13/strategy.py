import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        else:
            # Calculate the probability of the opponent cooperating
            opponent_cooperation_rate = sum(1 for action in opponent.history if action == axelrod.Action.C) / len(opponent.history)
            
            # Introduce some randomness based on the opponent's cooperation rate
            if random.random() < opponent_cooperation_rate:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
