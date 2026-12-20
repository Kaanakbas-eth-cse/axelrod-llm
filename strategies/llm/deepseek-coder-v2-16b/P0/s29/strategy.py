import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent has cooperated at least once, cooperate; otherwise, defect.
        if any(opponent_action == axelrod.Action.C for opponent_action in opponent.history):
            return axelrod.Action.C
        else:
            return axelrod.Action.D
