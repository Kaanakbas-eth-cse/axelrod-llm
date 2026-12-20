import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        my_history = self.history
        my_last_move = my_history[-1] if my_history else None
        opponent_last_move = opponent.history[-1] if opponent.history else None

        if opponent_last_move == axelrod.Action.C:
            return axelrod.Action.C
        elif opponent_last_move == axelrod.Action.D and my_last_move == axelrod.Action.C:
            if random.random() < 0.1:
                return axelrod.Action.D
            else:
                return axelrod.Action.C
        else:
            return axelrod.Action.D
