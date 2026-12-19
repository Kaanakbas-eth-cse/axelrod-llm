import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Start by cooperating
        
        # Count the number of times the opponent has cooperated and defected
        opponent_cooperations = opponent.history.count(axelrod.Action.C)
        opponent_defections = opponent.history.count(axelrod.Action.D)
        
        # Calculate the probabilities of the opponent's next move
        total_games = len(opponent.history)
        prob_cooperate = opponent_cooperations / total_games
        prob_defect = opponent_defections / total_games
        
        # Decide the next move based on the probabilities and a random factor
        if random.random() < prob_cooperate:
            return axelrod.Action.C  # Cooperate if the probability of cooperation is higher
        else:
            return axelrod.Action.D  # Defect otherwise
