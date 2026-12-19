import axelrod

class LLMStrategy(axelrod.Player):
    name = "LLMStrategy"

    def strategy(self, opponent):
        # If it's the first move, always cooperate
        if not opponent.history:
            return axelrod.Action.C
        
        # Consider the opponent's last move, accounting for a 5% noise probability
        last_move = opponent.history[-1]
        if self._random.random() < 0.05:
            # If there was a 5% chance of a flip, infer the intended action
            if last_move == axelrod.Action.C:
                last_move = axelrod.Action.D
            else:
                last_move = axelrod.Action.C
        
        # Mirror the opponent's last move (Tit-for-Tat strategy)
        return last_move
