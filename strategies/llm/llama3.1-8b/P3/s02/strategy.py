import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Calculate probability of copying the opponent's last action
        prob_copy = 0.8
        
        # Check if the opponent's last action was different from its action on average
        # over the last 10 moves
        if len(opponent.history) >= 10:
            avg_opponent_action = sum(1 for _ in range(10) if opponent.history[-1 - _] == axelrod.Action.D) / 10
            prob_copy *= 0.9 if avg_opponent_action > 0.5 else 1.1
        
        # With small probability, flip the chosen action
        if random.random() < 0.05:
            return axelrod.Action.D if self.strategy(opponent) == axelrod.Action.C else axelrod.Action.C
        
        # Choose to cooperate with higher probability if the opponent cooperated
        # in the last two moves
        if len(opponent.history) >= 2 and opponent.history[-1] == axelrod.Action.C and opponent.history[-2] == axelrod.Action.C:
            return axelrod.Action.C if random.random() < 0.7 else self.strategy(opponent)
        
        # Choose the action based on the probability of copying the opponent's last
        # action, adjusted by the number of moves without cooperation from the opponent
        num_no_coop = sum(1 for _ in opponent.history if _ == axelrod.Action.D)
        return axelrod.Action.C if num_no_coop == 0 or random.random() < prob_copy else self.strategy(opponent)
