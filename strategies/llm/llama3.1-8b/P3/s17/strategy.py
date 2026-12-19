import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if self._random.random() < 0.05:  # 5% chance of error
            return ax.Action.C if self.history else ax.Action.D

        # Calculate the probability of the opponent's next action
        prob_cooperate = (3 * 0.05 + 3 * opponent.history.count(ax.Action.C) + 
                          5 * opponent.history.count(ax.Action.D) + 
                          0 * opponent.history.count(ax.Action.C) + 
                          0 * opponent.history.count(ax.Action.D)) / (200 * 0.05 + 
                                                                     len(opponent.history))
        
        if prob_cooperate > 0.5:  # If the opponent is likely to cooperate
            return ax.Action.C
        else:  # The opponent is likely to defect, so defect too
            return ax.Action.D
