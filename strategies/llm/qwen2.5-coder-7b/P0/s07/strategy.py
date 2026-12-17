import axelrod as axl

class LLMStrategy(axl.Player):
    name = "Tit-For-Tat"
    classifier = {
        'memory_depth': 1, # Number of rounds of history to consider
        'stochastic': False,
        'long_run_time': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False
    }

    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C  # First move is always cooperate
        return opponent.history[-1]  # Copy the opponent's previous move
