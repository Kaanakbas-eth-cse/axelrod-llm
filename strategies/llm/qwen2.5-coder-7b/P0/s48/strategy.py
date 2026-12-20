import axelrod as axl

class LLMStrategy(axl.Player):
    name = "LLM Strategy"
    classifier = {
        'memory_depth': 1,
        'stochastic': True,
        'makes_use_of': set(),
        'long_run_time': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False
    }

    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C
        else:
            if self._random.random() < 0.05:  # 5% error rate
                return axl.Action.D
            else:
                return opponent.history[-1]
