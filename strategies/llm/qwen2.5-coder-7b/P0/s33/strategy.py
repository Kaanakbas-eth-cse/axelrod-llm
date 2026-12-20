import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Start with cooperation
        if not self.history:
            return axelrod.Action.C
        
        # Count the number of cooperations and defections from the opponent
        opponent_cooperations = opponent.history.count(axelrod.Action.C)
        opponent_defections = opponent.history.count(axelrod.Action.D)
        
        # Calculate the probability of defecting based on opponent's past behavior
        if opponent_defections == 0:
            # If the opponent has never defected, defect with a low probability
            defect_probability = 0.1
        else:
            # If the opponent has defected, defect more frequently
            defect_probability = opponent_defections / (opponent_cooperations + opponent_defections)
        
        # Use the generator provided by Axelrod to decide whether to defect
        if self._random.random() < defect_probability:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
