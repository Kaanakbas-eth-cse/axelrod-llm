import axelrod

class LLMStrategy(axelrod.Player):
    name = 'LLMStrategy'
    classifier = {
        'memory_depth': float('inf'),  # This strategy has infinite memory
        'stochastic': False,
        'long_run_time': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False,
    }

    def strategy(self, opponent):
        # If the opponent has not played yet, cooperate
        if not opponent.history:
            return axelrod.Action.C
        
        # Check for mutual cooperation in the past
        mutual_cooperation_count = sum(1 for me, them in zip(self.history, opponent.history) if me == axelrod.Action.C and them == axelrod.Action.C)
        
        # If there was mutual cooperation in the past, continue to cooperate
        if mutual_cooperation_count > 0:
            return axelrod.Action.C
        
        # Otherwise, defect
        return axelrod.Action.D
