import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if len(opponent.history) < 3:
            return ax.Action.C
        else:
            cooperate_prob = 0.5 + (self._random.random() - 0.5) * 0.3
            cooperate_prob *= 1 + 0.1 if opponent.history[-1] == ax.Action.C else -0.1
            cooperate_prob *= 0.8 if len([a for a in opponent.history[-5:] if a == ax.Action.C]) >= 3 else 1.2
            return ax.Action.C if cooperate_prob > self._random.random() else ax.Action.D
