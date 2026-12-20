import axelrod as axl

class LLMStrategy(axl.Player):
    name = 'LLMStrategy'
    classifier = {
        'memory_depth': 1,  # We only need to remember the last action of the opponent
        'stochastic': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False
    }

    def strategy(self, opponent):
        if len(self.history) == 0:
            return axl.Action.C  # Cooperate on the first move
        else:
            return opponent.history[-1]  # Mirror the opponent's last move
