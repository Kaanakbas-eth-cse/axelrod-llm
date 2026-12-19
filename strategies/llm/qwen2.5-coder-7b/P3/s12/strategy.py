import axelrod as axl

class LLMStrategy(axl.Player):
    name = "LLMStrategy"
    classifier = {
        'memory_depth': float('inf'),  # Infinite memory to remember all past interactions
        'stochastic': True,
        'inspects_opponent_history': True,
        'makes_use_of': {'length'},
        'long_run_time': False,
        'manipulates_state': False,
        'manipulates_opponent': False,
    }

    def __init__(self):
        super().__init__()
        self.cooperate_probability = 0.95

    def strategy(self, opponent):
        # Always cooperate on the first move
        if not self.history:
            return axl.Action.C

        # Get the last actions of both players
        last_opponent_action = opponent.history[-1]
        last_my_action = self.history[-1]

        # If the opponent defects, increase the probability of defecting next
        if last_opponent_action == axl.Action.D:
            self.cooperate_probability *= 0.9
            self.cooperate_probability = max(0.05, self.cooperate_probability)

        # If the opponent cooperates, reset the probability
        if last_opponent_action == axl.Action.C:
            self.cooperate_probability = 0.95

        # Decide whether to cooperate or defect based on the probability
        if self._random.random() < self.cooperate_probability:
            return axl.Action.C
        else:
            return axl.Action.D
