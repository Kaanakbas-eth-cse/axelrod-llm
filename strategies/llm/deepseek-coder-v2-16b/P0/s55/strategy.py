import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Cooperate on the first move
        opponent_actions = opponent.history
        if len(opponent_actions) < 5:
            return axelrod.Action.C  # Cooperate for the first few rounds
        opponent_last_five = opponent_actions[-5:]
        opponent_defect_ratio = opponent_last_five.count(axelrod.Action.D) / 5.0
        if self._random.random() < opponent_defect_ratio:
            return axelrod.Action.D  # Defect with a probability based on the opponent's defect ratio
        else:
            return axelrod.Action.C  # Cooperate otherwise
