import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) < 200:
            # If opponent has played less than 200 rounds, always defect
            return axelrod.Action.D
        else:
            # Calculate the probability of opponent cooperating in the last round
            opponent_coop_prob = len(opponent.history[-200:]) / 200
            # If the opponent cooperated more than 50% of the time, cooperate
            if opponent_coop_prob > 0.5:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
