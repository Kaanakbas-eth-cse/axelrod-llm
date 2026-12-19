import axelrod

class LLMStrategy(axelrod.Player):
    name = "LLMStrategy"

    def strategy(self, opponent):
        # Start by cooperating
        if not self.history:
            return axelrod.Action.C
        
        # Mirror the opponent's last move
        last_opponent_move = opponent.history[-1]
        if last_opponent_move == axelrod.Action.C:
            return axelrod.Action.C
        else:
            # With a small probability, defect randomly
            if self._random.random() < 0.1:
                return axelrod.Action.D
            else:
                return axelrod.Action.C
