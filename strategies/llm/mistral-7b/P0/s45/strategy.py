from axelrod import Player, Action
import math, random, copy

class LLMStrategy(Player):
    name = "LLMCorrected"
    version = "1.0"

    def strategy(self, opponent):
        # Mixed strategy that changes based on opponent's past actions
        if not self.history or len(self.history) < 20:
            # Initial 20 rounds, mimic random behavior
            action = Action.choose(self._random.sample([Action.C, Action.D], 1))
        else:
            # Analyze the opponent's strategy
            opp_strategy = self.opponent_strategy()

            # Favor cooperation if opponent tends to cooperate
            if (sum(1 for action in opponent.history if action == Action.C) / len(opponent.history)) > 0.6:
                action = Action.C

            # Otherwise, defect to exploit the opponent's cooperative tendencies
            else:
                action = Action.D

        return action

    def opponent_strategy(self):
        # Calculate the opponent's strategy based on past actions
        if len(self.history) >= len(opponent.history) and self.history[-len(opponent.history):] == opponent.history:
            return self.strategy
        elif len(self.history) > len(opponent.history) and any(self.history[:len(opponent.history)] == opponent.history for opponent in self.opponents):
            return self.strategy
        else:
            return Action.choose(self.opponents.keys())
