import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        my_history = self.history
        my_last_action = my_history[-1] if my_history else None
        opponent_history = opponent.history
        opponent_last_action = opponent_history[-1] if opponent_history else None

        if len(my_history) == 0 or len(opponent_history) == 0:
            # If we haven't seen an opponent's action, we must cooperate
            return axelrod.Action.C

        if my_last_action == axelrod.Action.C and opponent_last_action == axelrod.Action.C:
            # If both of us cooperated in the last round, cooperate again
            return axelrod.Action.C

        if opponent_last_action == axelrod.Action.C and len(my_history) >= 10:
            # If the opponent cooperated and we've seen 10 or more rounds,
            # and we didn't cooperate in the last round, defect
            return axelrod.Action.D

        if opponent_last_action == axelrod.Action.C and len(my_history) < 10:
            # If the opponent cooperated and we've seen less than 10 rounds,
            # cooperate to encourage the opponent to cooperate
            return axelrod.Action.C

        if my_last_action == axelrod.Action.C and len(opponent_history) >= 10:
            # If we cooperated and the opponent has seen 10 or more rounds,
            # and they didn't cooperate in the last round, defect
            return axelrod.Action.D

        # Otherwise, we'll defect to punish the opponent for not cooperating
        return axelrod.Action.D
