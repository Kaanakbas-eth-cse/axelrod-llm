import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) < 2 or opponent.history[-1] == axelrod.Action.C:
            # Cooperate on the first two rounds or if the opponent has cooperated
            return axelrod.Action.C
        else:
            # Otherwise, mirror the opponent's last action with a 90% chance
            if self._random.random() < 0.9:
                return opponent.history[-1]
            # or defect with a 10% chance
            return axelrod.Action.D
