import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        my_history = self.history[len(opponent.history):len(self.history)]
        opponent_history = opponent.history[len(my_history):]

        if not my_history:
            return axelrod.Action.C

        if opponent_history and opponent_history[-1] == axelrod.Action.D:
            if my_history[-1] == axelrod.Action.D:
                return axelrod.Action.D
            else:
                return axelrod.Action.C

        return axelrod.Action.C
