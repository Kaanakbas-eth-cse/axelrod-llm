import axelrod as axl

class LLMStrategy(axl.Player):
    name = "Random Tit for Tat"
    classifier = {
        'memory_depth': 1,  # We only remember one round of history
        'stochastic': True, # Introduces randomness
        'long_run_time': False,
        'manipulates Opponent': False,
        'inspects source': False,
        'manipulates_source': False,
        'identifies Opponent': False,
        'contests cooperation': False,
        'uses memory': False,
    }

    def strategy(self, opponent):
        # Start by cooperating
        if not self.history:
            return axl.Action.C
        
        # Mirror the opponent's previous move
        last_opponent_move = opponent.history[-1]
        return last_opponent_move
        
        # Introduce randomness
        if self._random.random() < 0.05:  # 5% chance to defect
            return axl.Action.D
