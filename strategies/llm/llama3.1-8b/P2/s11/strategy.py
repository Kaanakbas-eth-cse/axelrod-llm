import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # If we have 10 rounds of cooperation with this opponent, we stick to cooperate
        if len(opponent.history) >= 10 and all(action == ax.Action.C for action in opponent.history[-10:]):
            return ax.Action.C

        # If we have not cooperated with this opponent yet, we cooperate
        if not any(self.history[i] == ax.Action.D and opponent.history[i] == ax.Action.D for i in range(len(self.history))):
            return ax.Action.C

        # Otherwise, we randomly choose between cooperate and defect
        return ax.Action.C if self._random.random() < 0.5 else ax.Action.D
