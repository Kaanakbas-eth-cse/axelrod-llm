import random
import axelrod

class LLMStrategy(axelrod.Player):
    """
    This strategy uses a tit-for-tat approach with a probability of randomly
    cooperating even after a defection to encourage leniency. It also includes
    a mechanism to detect and counter potential cycles of defection from opponents.
    """
    
    name = 'LLMStrategy'
    classifier = {
        'memory_depth': float('inf'),  # remembers all previous actions
        'stochastic': True,           # uses randomness in its strategy
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False
    }
    
    def strategy(self, opponent):
        """
        Determine the next action based on the opponent's history and a probabilistic
        model to encourage cooperation and deter defection.
        """
        if not opponent.history:
            return axelrod.Action.C
        
        # Detect potential cycles of defection
        if len(opponent.history) >= 3 and opponent.history[-3:] == [axelrod.Action.D, axelrod.Action.D, axelrod.Action.D]:
            return axelrod.Action.D
        
        # Tit-for-tat with a probability of random cooperation
        if opponent.history[-1] == axelrod.Action.C:
            if self._random.random() < 0.95:  # 95% chance to cooperate
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        else:
            if self._random.random() < 0.05:  # 5% chance to cooperate after defection
                return axelrod.Action.C
            else:
                return axelrod.Action.D
