import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Start with cooperation
        if not self.history:
            return axelrod.Action.C
        
        # Check if the opponent defected in the previous round
        if opponent.history[-1] == axelrod.Action.D:
            # With a small probability, forgive the opponent's defection
            if self._random.random() < 0.1:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        else:
            # Otherwise, cooperate
            return axelrod.Action.C
