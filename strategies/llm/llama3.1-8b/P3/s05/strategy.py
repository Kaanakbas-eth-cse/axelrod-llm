import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        my_history = self.history
        opponent_history = opponent.history
        # Check the length of the history
        if len(my_history) < 5:
            # At the start, cooperate
            return axelrod.Action.C
        # If the opponent has defected more than 2 times in a row,
        # defect on the next turn and remember the current move
        if (opponent_history[-1] == axelrod.Action.D and 
            opponent_history[-2] == axelrod.Action.D and 
            opponent_history[-3] == axelrod.Action.D and 
            opponent_history[-4] == axelrod.Action.D):
            return axelrod.Action.D
        # Mirror the opponent's last move
        if opponent_history:
            last_move = opponent_history[-1]
        else:
            # The opponent has never moved before. We'll start by cooperating.
            return axelrod.Action.C
        # If the opponent defected last time, defect with a small probability
        if last_move == axelrod.Action.D:
            return random.choice([axelrod.Action.C, axelrod.Action.D]) if random.random() < 0.1 else axelrod.Action.D
        # If the opponent cooperated last time, mirror their move
        return last_move

    def name(self):
        return 'LLMStrategy'

    def author(self):
        return 'Your Name'
