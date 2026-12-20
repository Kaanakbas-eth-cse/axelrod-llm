import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Start by cooperating
        if not self.history:
            return axelrod.Action.C
        
        # Analyze the opponent's history for patterns
        def count_consecutive_actions(actions):
            return sum(1 for i in range(len(actions)-1) if actions[i] == actions[i+1])
        
        opponent_pattern = count_consecutive_actions(opponent.history)
        
        # If the opponent is defecting consistently, defect
        if opponent_pattern >= 10:
            return axelrod.Action.D
        
        # Otherwise, cooperate
        return axelrod.Action.C
