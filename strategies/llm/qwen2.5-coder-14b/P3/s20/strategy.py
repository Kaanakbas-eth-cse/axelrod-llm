import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Initialize cooperation and defection counts
        cooperate_count = opponent.history.count(axelrod.Action.C)
        defect_count = opponent.history.count(axelrod.Action.D)
        
        # Calculate the probability of the opponent defecting
        total_plays = len(opponent.history)
        if total_plays == 0:
            # Start with a default probability
            defect_prob = 0.5
        else:
            defect_prob = defect_count / total_plays
        
        # Introduce a randomness factor to simulate mistakes
        if self._random.random() < 0.05:
            # Introduce a random error in action
            return self._random.choice([axelrod.Action.C, axelrod.Action.D])
        
        # Decide the action based on the opponent's defect probability
        if defect_prob > 0.5:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
