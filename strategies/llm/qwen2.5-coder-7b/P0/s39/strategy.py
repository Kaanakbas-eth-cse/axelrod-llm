import axelrod

class LLMStrategy(axelrod.Player):
    name = "LLM Strategy"

    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Initial cooperation
        elif opponent.defections > 0.5 * len(opponent.history):
            return self._random.choice([axelrod.Action.C, axelrod.Action.D])  # Random after 50% defection
        else:
            return opponent.history[-1]  # Copy the opponent's last move
