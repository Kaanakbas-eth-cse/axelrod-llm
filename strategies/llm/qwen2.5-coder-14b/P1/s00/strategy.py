import axelrod

class LLMStrategy(axelrod.Player):
    """A player that starts by cooperating and then defects if the opponent defects."""
    
    name = 'LLMStrategy'
    classifier = {
        'memory_depth': 1,  # Only considers the opponent's last move.
        'stochastic': False,
        'long_run_time': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False
    }
    
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C  # Cooperate on the first move.
        if opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D  # Defect if the opponent defected last round.
        return axelrod.Action.C  # Cooperate otherwise.
