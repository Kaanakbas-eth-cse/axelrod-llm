from axelrod import Action, Player
import math
import random

class LLMStrategy(Player):
    name = "LLM Strategy"

    def strategy(self, opponent):
        past_moves = self.history + opponent.history
        # Here we use the Tit-for-Tat strategy with a small randomness to avoid getting stuck in endless cycles of cooperation/defection
        my_last_move = self.history[-1] if self.history else None
        opponent_last_move = opponent.history[-1] if opponent.history else None
        tit_for_tat = Action.C if (my_last_move == Action.C and opponent_last_move == Action.C) or \
                      (my_last_move == Action.D and opponent_last_move == Action.D) else Action.D

        # Introduce a small randomness factor to the strategy
        randomness_threshold = 0.1
        if self._random.random() < randomness_threshold:
            # Defect randomly to introduce uncertainty for the opponent
            if my_last_move == tit_for_tat:
                return Action.D
            else:
                return tit_for_tat
        else:
            # Otherwise, follow the Tit-for-Tat strategy
            return tit_for_tat
