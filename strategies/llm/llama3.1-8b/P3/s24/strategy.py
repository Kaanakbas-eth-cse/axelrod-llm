import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        """Tournament strategy that mixes cooperation and defection based on past history."""
        history_length = 100  # Number of rounds to consider for historical analysis
        action_history = list(zip(self.history[-history_length:], opponent.history[-history_length:]))
        
        # Calculate the number of cooperative and defective actions from both sides
        coops = [(action, opponent_action) for action, opponent_action in action_history if action == ax.Action.C and opponent_action == ax.Action.C] + \
               [(opponent_action, action) for action, opponent_action in action_history if action == ax.Action.C and opponent_action == ax.Action.D]
        defects = [(action, opponent_action) for action, opponent_action in action_history if action == ax.Action.D and opponent_action == ax.Action.C] + \
                  [(opponent_action, action) for action, opponent_action in action_history if action == ax.Action.D and opponent_action == ax.Action.D]
        
        # Calculate the probability of cooperation based on past history
        coop_prob = len(coops) / (len(coops) + len(defects) + 0.001)  # Add 0.001 to avoid division by zero
        
        # Apply mistake probability
        mistake_prob = 0.05
        
        # Generate random number for action choice
        random_number = random.random()
        
        # Choose action based on historical analysis and random choice
        if random_number < mistake_prob:
            return random.choice([ax.Action.C, ax.Action.D])
        elif coop_prob > 0.5:
            return ax.Action.C
        else:
            return ax.Action.D
