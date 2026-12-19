import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If there's no history, cooperate initially
        if not opponent.history:
            return axelrod.Action.C
        
        # Calculate the score difference of the last round
        last_round = (self.history[-1], opponent.history[-1])
        if last_round == (axelrod.Action.C, axelrod.Action.C):
            score_diff = 2
        elif last_round == (axelrod.Action.C, axelrod.Action.D):
            score_diff = -3
        elif last_round == (axelrod.Action.D, axelrod.Action.C):
            score_diff = 3
        else:  # last_round == (axelrod.Action.D, axelrod.Action.D)
            score_diff = -1
        
        # Adjust strategy based on score difference and a random factor
        if score_diff >= 0 or self._random.random() < 0.1:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
