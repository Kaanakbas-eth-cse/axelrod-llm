import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If this is the first round or opponent defected last round
        if not self.history or opponent.history[-1] == axelrod.Action.D:
            # Cooperate
            return axelrod.Action.C
        # If there was a mistake in the opponent's last action
        elif self._random.random() < 0.05:
            # Defect
            return axelrod.Action.D
        # Otherwise, tit-for-tat: mirror the opponent's last action
        else:
            return opponent.history[-1]
