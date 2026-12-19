import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C  # Cooperate on the first move
        elif len(self.history) < 3:
            return axelrod.Action.C  # Cooperate for the first few rounds
        else:
            # Calculate the average payoff of the last 3 rounds
            last_rounds = self.history[-3:]
            self_payoffs = [3 if (a, b) == (axelrod.Action.C, axelrod.Action.C) else 0 if (a, b) == (axelrod.Action.C, axelrod.Action.D) else 5 if (a, b) == (axelrod.Action.D, axelrod.Action.C) else 1 for a, b in zip(last_rounds, opponent.history[-3:])]
            avg_payoff = sum(self_payoffs) / len(self_payoffs)
            
            # If the average payoff is high enough, defect; otherwise, cooperate
            if avg_payoff > 2:
                return axelrod.Action.D
            else:
                return axelrod.Action.C
