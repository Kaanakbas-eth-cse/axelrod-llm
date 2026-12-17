import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        # Start by cooperating
        if not self.history:
            return axl.Action.C
        
        # Respond to the opponent's previous move
        opponent_last_move = opponent.history[-1]
        if opponent_last_move == axl.Action.C:
            return axl.Action.C  # Cooperate if the opponent cooperated
        else:
            return axl.Action.D  # Defect if the opponent defected
