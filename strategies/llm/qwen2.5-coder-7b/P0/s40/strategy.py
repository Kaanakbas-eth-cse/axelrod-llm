import axelrod

class LLMStrategy(axelrod.Player):
    name = "LLMStrategy"
    classifier = {
        'memory_depth': float('inf'),  # The memory length of the strategy
        'stochastic': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False,
    }

    def strategy(self, opponent):
        # Check if this is the first round or if the opponent has defected in the last round
        if not self.history or opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.C  # Cooperate if it's the first round or the opponent has defected
        else:
            return axelrod.Action.D  # Defect if the opponent has cooperated in the last round
