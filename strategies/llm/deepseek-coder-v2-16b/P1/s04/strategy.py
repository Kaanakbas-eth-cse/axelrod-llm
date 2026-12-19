import axelrod
import random

class LLMStrategy(axelrod.Player):
    """
    A strategy that mimics tit-for-tat but defects if mutual cooperation
    has not occurred recently. It cooperates on the first move and
    then follows a rule based on recent history:
    - Cooperate if the opponent has cooperated in the last few rounds.
    - Defect if the opponent has defected in the last few rounds.
    """
    def __init__(self):
        super().__init__()
        self.name = "LLMStrategy"
        self.classifier = {
            'memory_depth': float('inf'),  # Memory of the player
            'stochastic': False,           # The strategy is not stochastic
            'long_run_average': None,       # No long-run-average implemented
            'inspects_self': False,        # The strategy does not inspect itself
            'manipulates_state': False,    # The strategy does not manipulate the state
        }

    def strategy(self, opponent):
        # Cooperate on the first move
        if not self.history:
            return axelrod.Action.C
        
        # Check the last few rounds to decide cooperation or defection
        recent_cooperations = sum(1 for i in range(1, len(self.history)+1) if self.history[-i] == axelrod.Action.C and opponent.history[-i] == axelrod.Action.C)
        if recent_cooperations > 0:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
