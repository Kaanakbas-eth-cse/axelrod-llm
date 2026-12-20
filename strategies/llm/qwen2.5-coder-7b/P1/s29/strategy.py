import axelrod as axl

class LLMStrategy(axl.Player):
    name = "LLMStrategy"
    classifier = {
        'memory_depth': float('inf'),
        'stochastic': True,
        'inspects_opponent_history': True,
        'long_run_time': False,
        'manipulates_opponent': False,
    }

    def strategy(self, opponent):
        # If this is the first round, choose C
        if not self.history:
            return axl.Action.C

        # Choose D if the opponent has ever defected
        if axl.Action.D in opponent.history:
            return axl.Action.D

        # Otherwise, copy the opponent's last action
        return opponent.history[-1]
