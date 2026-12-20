import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        my_history = self.history[1:]  # since self.history[0] is undefined
        opponent_history = opponent.history[1:]  # since opponent.history[0] is undefined

        if not opponent_history:  # opponent has not moved yet
            return axelrod.Action.C

        my_last_move = my_history[-1]
        opponent_last_move = opponent_history[-1]

        # Check if opponent flipped their last move by mistake
        if (opponent_last_move == axelrod.Action.D and my_last_move == axelrod.Action.C and
            self._random.random() < 0.05):
            return axelrod.Action.C

        # Standard Tit-for-Tat behavior
        return opponent_last_move
