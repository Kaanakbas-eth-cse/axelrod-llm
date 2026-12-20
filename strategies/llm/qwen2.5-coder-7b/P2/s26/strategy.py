import axelrod

class LLMStrategy(axelrod.Player):
    name = "LLM Strategy"
    classifier = {
        'memory_depth': float('inf'),  # Memory grows with history
        'stochastic': False,
        'makes_use_of': set(),
        'long_run_time': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False,
    }

    def strategy(self, opponent):
        if not self.history or opponent.history:
            return axelrod.Action.C  # Start by cooperating
        elif self.history[-1] == axelrod.Action.C and opponent.history[-1] == axelrod.Action.C:
            return axelrod.Action.C  # Continue cooperating if both cooperated last round
        else:
            return axelrod.Action.D  # Defect if the opponent has defected
