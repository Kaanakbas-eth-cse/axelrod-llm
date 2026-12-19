import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            # Start with cooperation
            return axelrod.Action.C
        
        # Calculate the average payoff of the opponent's previous choices
        opponent_payoff = 0
        for i in range(len(self.history)):
            if self.history[i] == axelrod.Action.C and opponent.history[i] == axelrod.Action.C:
                opponent_payoff += 3
            elif self.history[i] == axelrod.Action.C and opponent.history[i] == axelrod.Action.D:
                opponent_payoff += 5
            elif self.history[i] == axelrod.Action.D and opponent.history[i] == axelrod.Action.C:
                opponent_payoff += 0
            elif self.history[i] == axelrod.Action.D and opponent.history[i] == axelrod.Action.D:
                opponent_payoff += 1
        
        average_opponent_payoff = opponent_payoff / len(self.history)
        
        # Decide to cooperate or defect based on the average payoff
        if average_opponent_payoff > 3:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
