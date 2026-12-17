import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        # Always cooperate initially
        if not self.history:
            return axl.Action.C
        
        # Defect if the opponent defects more than cooperates
        if opponent.cooperations < opponent.defections:
            return axl.Action.D
        
        # Otherwise, copy the opponent's last move
        return opponent.history[-1]
