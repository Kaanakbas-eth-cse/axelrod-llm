import axelrod as axl

class LLMStrategy(axl.Player):
    name = 'Tit for Tat'
    classifier = {
        'memory_depth': 1,
        'stochastic': False,
        'inspects_opponent_history': True,
        'manipulates_opponent': False,
    }

    def strategy(self, opponent: axl.Player) -> axl.Action:
        if not self.history:
            return axl.Action.C
        return opponent.history[-1]
