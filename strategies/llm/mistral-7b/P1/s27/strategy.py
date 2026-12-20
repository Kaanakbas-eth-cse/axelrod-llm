from axelrod import Player, Action, check_strategy

class LLMStrategy(Player):
    """Lemma of Multi-Step Cooperation (LMM) strategy"""

    def strategy(self, opponent):
        history = self.history + opponent.history
        if len(history) > 200:
            history = history[-200:]

        if self._random.random() < 0.5:
            # Cooperate with the opponent if the sum of the last 100 actions is mostly cooperative
            if sum([1 for action in history[-100:] if action == Action.C]) > sum([1 for action in history[-100:] if action == Action.D]):
                return Action.C
        return Action.D

check_strategy(LLMStrategy)
