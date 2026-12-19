import axelrod as axl

class LLMStrategy(axl.Player):
    name = "Tit-For-Tat"
    classifier = {
        'memory_depth': 1,
        'stochastic': False,
        'makes_use_of': set(),
        'long_run_time': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False,
    }

    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C
        return opponent.history[-1]
