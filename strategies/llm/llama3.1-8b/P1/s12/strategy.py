import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return ax.Action.C  # First round, cooperate
        else:
            self_opponent_history = self.history[-len(opponent.history):]
            our_past_actions = self_opponent_history[-1]
            opponent_past_actions = opponent.history[-1]

            if opponent_past_actions == ax.Action.D:
                # Mutate to defect with increasing probability if opponent defects
                mutation_prob = min(0.9, len(self.history[-len(opponent.history):]) / (len(opponent.history) * 0.1))
                return ax.Action.D if self._random.random() < mutation_prob else ax.Action.C
            else:
                return ax.Action.C  # Otherwise, cooperate as in Tit-for-Tat
