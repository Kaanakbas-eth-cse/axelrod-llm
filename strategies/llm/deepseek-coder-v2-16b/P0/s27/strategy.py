import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Always cooperate if opponent has never defected
        if not any(action == 'D' for action in opponent.history):
            return axelrod.Action.C
        # Otherwise, use a random strategy if the opponent has a history of cooperation
        elif any(action == 'C' for action in opponent.history):
            return axelrod.Action.C if self._random.random() < 0.5 else axelrod.Action.D
        # Otherwise, defect
        else:
            return axelrod.Action.D
