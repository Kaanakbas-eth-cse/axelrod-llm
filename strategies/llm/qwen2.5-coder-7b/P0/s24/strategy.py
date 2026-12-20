import axelrod as axl

class LLMStrategy(axl.Player):
    name = "Tit for Tat with Mutation"
    classifier = {
        'memory_depth': 1,
        'stochastic': True,
        'inspects_opponent_history': True,
        'manipulates_opponent': False,
    }

    def __init__(self):
        super().__init__()
        self.mutation_rate = 0.05

    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C
        last_opponent_action = opponent.history[-1]
        my_last_action = self.history[-1] if self.history else axl.Action.C
        if last_opponent_action == axl.Action.D:
            if self._random.random() < self.mutation_rate:
                return axl.Action.D
            return my_last_action
        return last_opponent_action
