import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        my_history = self.history[1:]
        opponent_history = opponent.history
        
        # Always defect against a copy of itself
        if opponent_history[-len(my_history):] == my_history:
            return axelrod.Action.D

        # Cooperate on the first round
        if len(my_history) == 0:
            return axelrod.Action.C

        # Cooperate with probability 0.7, unless opponent defected on previous round
        cooperate_prob = 0.7
        if opponent_history[-1] == axelrod.Action.D:
            cooperate_prob = 0.0

        if self._random.random() < cooperate_prob:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
