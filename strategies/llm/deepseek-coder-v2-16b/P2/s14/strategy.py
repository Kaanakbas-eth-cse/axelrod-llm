import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If the opponent's history is empty, default to cooperate
        if not opponent.history:
            return axelrod.Action.C
        
        # Calculate the average payoff of the opponent
        opponent_payoffs = [5 if (you, other) == (axelrod.Action.C, axelrod.Action.D) else 0 for you, other in zip(self.history, opponent.history)]
        average_opponent_payoff = sum(opponent_payoffs) / len(opponent_payoffs) if opponent_payoffs else 0
        
        # If the average payoff of the opponent is high, cooperate, otherwise defect
        if average_opponent_payoff > 3:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
