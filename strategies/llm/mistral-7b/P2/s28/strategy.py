from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM Strategy"
    version = "1.0"

    def strategy(self, opponent):
        my_cooperation = self.history[-1] if self.history else None
        opponent_cooperation = opponent.history[-1] if opponent.history else None

        # Calculate the frequency of cooperation for both players
        self_cooperation_frequency = len([action for action in self.history if action == Action.C]) / len(self.history) if self.history else 0
        opponent_cooperation_frequency = len([action for action in opponent.history if action == Action.C]) / len(opponent.history) if opponent.history else 0

        # Make a decision based on the cooperation frequencies
        if self_cooperation_frequency > 0.6 and opponent_cooperation_frequency > 0.6:
            return Action.C  # Cooperate if both players have cooperated more than 60% of the time
        elif self_cooperation_frequency > 0.6 and opponent_cooperation_frequency < 0.4:
            return Action.D  # Defect if I have cooperated more than 60% of the time and the opponent has not
        elif self_cooperation_frequency < 0.4 and opponent_cooperation_frequency > 0.6:
            return Action.C  # Cooperate if I have not cooperated more than 60% of the time and the opponent has
        else:
            return Action.D  # Defect in all other cases
