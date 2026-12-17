import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        # If history is empty, start by cooperating
        if not self.history:
            return axl.Action.C
        
        # Calculate the number of rounds played
        round_number = len(self.history)
        
        # Use the generator provided by Axelrod for randomness
        if self._random.random() < 0.15:
            return axl.Action.C  # Cooperate 15% of the time regardless of opponent's history
        
        # If the opponent has defected more than 50% of the time, defect
        if opponent.defections / round_number > 0.5:
            return axl.Action.D
        
        # Otherwise, defect 10% of the time or cooperate randomly
        if self._random.random() < 0.10 or opponent.cooperations / round_number < 0.4:
            return axl.Action.D
        else:
            return axl.Action.C
