import axelrod

class LLMStrategy(axelrod.Player):
    name = "LLM Strategy"
    classifier = {
        'memory_depth': float('inf'),  # The memory grows with the history
        'stochastic': True,
        'makes_use_of': [],
        'long_run_time': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False,
    }

    def strategy(self, opponent):
        if not self.history:  # First move: always cooperate
            return axelrod.Action.C
        
        # Calculate the ratio of cooperation to defection for the opponent
        num_cooperations = opponent.history.count(axelrod.Action.C)
        num_defections = opponent.history.count(axelrod.Action.D)
        total_moves = len(opponent.history)
        cooperation_ratio = num_cooperations / total_moves if total_moves > 0 else 0.5
        
        # Use the cooperation ratio to determine the probability of cooperating
        prob_cooperate = cooperation_ratio
        
        # Generate a random number to decide the action
        if self._random.random() < prob_cooperate:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
