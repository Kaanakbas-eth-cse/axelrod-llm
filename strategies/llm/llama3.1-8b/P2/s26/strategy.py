import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        my_history = self.history
        opponent_history = opponent.history
        
        if len(my_history) == 0 or len(opponent_history) == 0:
            # First move, choose C (cooperate)
            return axelrod.Action.C
        
        if self._random.random() < 0.5:
            # Randomly choose to cooperate or defect
            return axelrod.Action.C
        else:
            # Remember the opponent's last move and mirror it
            if opponent_history[-1] == axelrod.Action.C:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
