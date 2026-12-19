import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent has defected in the previous round, defect
        if opponent.history and opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        else:
            # Otherwise, cooperate with a probability based on the opponent's history
            cooperate_prob = len(opponent.history) / (len(opponent.history) + 1)
            return axelrod.Action.C if self._random.random() < cooperate_prob else axelrod.Action.D
