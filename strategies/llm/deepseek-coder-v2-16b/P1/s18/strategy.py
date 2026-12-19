import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axelrod.Action.C  # Cooperate on the first move
        if self.round_number <= 20:  # Initial 20 rounds, can be adjusted
            return axelrod.Action.C  # Cooperate in the first 20 rounds
        if self._random.random() < 0.9:  # 90% chance to defect if not in the first 20 rounds
            return axelrod.Action.D
        return axelrod.Action.C  # Cooperate otherwise
