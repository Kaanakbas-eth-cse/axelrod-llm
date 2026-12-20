from axelrod import Player, Action
import random, math

class LLMStrategy(Player):
    name = "LLM"

    def strategy(self, opponent):
        # Start by cooperating and then follow the opponent's last move
        if not self.history or len(self.history) < 2:
            return Action.C

        # Remember the last 10 moves of the opponent
        opponent_moves = opponent.history[-10:]

        # If the opponent has only cooperated in the last 10 moves, cooperate
        if all(move == Action.C for move in opponent_moves):
            return Action.C
        else:
            # Otherwise defect
            return Action.D
