from axelrod import Player, Action
import random, math

class LLMStrategy(Player):

    name = "RandomCooperative"
    version = "1.0"

    def strategy(self, opponent):
        noise_threshold = 0.05
        cooperative_rate = 0.75

        # Adjust the cooperative rate to account for the flipping noise
        adjusted_cooperative_rate = cooperative_rate - (1 - cooperative_rate) * noise_threshold

        if len(self.history) >= len(opponent.history):
            recent_actions = self.history[-50:]  # consider last 50 moves
        else:
            recent_actions = opponent.history[-50:]

        # Count the number of cooperative actions in the recent history
        cooperative_count = sum([action == Action.C for action in recent_actions])

        # Return C if the cooperative action has a majority in the recent history
        if cooperative_count > len(recent_actions) // 2:
            return Action.C

        # Return D otherwise
        return Action.D
