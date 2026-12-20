import axelrod as axl

class LLMStrategy(axl.Player):
    name = 'Tit-for-Two-Tats with Random Cooperation'
    classifier = {
        'memory_depth': 3,
        'stochastic': True,
        'makes_use_of': set(),
        'long_run_time': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False
    }

    def strategy(self, opponent):
        if not opponent.history:
            return axl.Action.C
        elif len(opponent.history) == 1:
            return axl.Action.C if self._random.random() < 0.7 else axl.Action.D
        elif len(opponent.history) == 2:
            if opponent.history[-2:] == [axl.Action.C, axl.Action.C]:
                return axl.Action.C
            else:
                return axl.Action.D
        else:
            if opponent.history[-3:] == [axl.Action.C, axl.Action.C, axl.Action.C]:
                return axl.Action.C
            else:
                return axl.Action.D
