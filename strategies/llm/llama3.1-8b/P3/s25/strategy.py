import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        """
        Returns an action (C or D) based on opponent's history, the player's history,
        and a random chance of action choice.
        """
        # Calculate probability of cooperation based on opponent's history
        opponent_coop_rate = len(opponent.history) / (len(opponent.history) + 1)
        
        # Random chance of action choice
        random_chance = 0.05
        
        # Add opponent's cooperation rate and random chance to the probability
        # of cooperation. Make sure the probability is within [0, 1].
        coop_prob = (opponent_coop_rate + random_chance) / (1 + random_chance)
        
        # If the opponent has cooperated before, and there is a high chance
        # of cooperation in the future, return C; otherwise, return D
        if coop_prob > 0.5:
            return ax.Action.C
        else:
            return ax.Action.D
