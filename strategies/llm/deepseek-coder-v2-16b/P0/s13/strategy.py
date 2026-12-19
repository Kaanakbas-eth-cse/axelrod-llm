import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Tit for Tat strategy with a small probability to defect
        if len(self.history) == 0:
            return axelrod.Action.C  # Cooperate on the first move
        elif len(self.history) < 5:  # Cooperate for the first few rounds
            return axelrod.Action.C
        else:
            # Tit for Tat: Cooperate if the opponent cooperated in the previous round
            if opponent.history[-1] == axelrod.Action.C:
                if self._random.random() < 0.1:  # 10% chance to defect
                    return axelrod.Action.D
                else:
                    return axelrod.Action.C
            else:
                return axelrod.Action.D
