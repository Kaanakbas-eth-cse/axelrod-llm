import axelrod

class LLMStrategy(axelrod.Player):
    name = "LLMStrategy"

    def strategy(self, opponent):
        # If there's no history, cooperate
        if not self.history:
            return axelrod.Action.C
        
        # Otherwise, default to tit-for-tat
        last_opponent_move = opponent.history[-1]
        if last_opponent_move == axelrod.Action.C:
            return axelrod.Action.C
        else:
            # With a small probability, defect to avoid getting trapped in a cycle
            if self._random.random() < 0.05:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
