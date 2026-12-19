import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Check if the opponent has a history
        if len(opponent.history) == 0:
            # If the opponent has no history, cooperate
            return axelrod.Action.C
        
        # Calculate the probability of cooperating based on the opponent's history
        cooperate_prob = 0.95  # Starting probability of cooperating
        
        # Update the probability based on the opponent's actions in the last few rounds
        if len(opponent.history) > 5:
            last_actions = opponent.history[-5:]
            if 'D' in last_actions:
                # If the opponent has defected in the last 5 rounds, decrease cooperation probability
                cooperate_prob = max(0.5, cooperate_prob - 0.1)
        
        # Make a decision based on the calculated probability
        if self._random.random() < cooperate_prob:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
