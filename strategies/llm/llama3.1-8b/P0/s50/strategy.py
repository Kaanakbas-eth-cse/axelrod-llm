import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        my_history = self.history[1:]  # Since we don't know if the opponent is
        opponent_history = opponent.history[:-1]  # ourselves, we need to look at
        moves = [(my_history[i-1], opponent_history[i-1]) for i in range(1, len(my_history) + 1)]
        cooperates = len([m for m in moves if m[0] == ax.Action.C])
        defectors = len([m for m in moves if m[1] == ax.Action.D])
        
        if len(my_history) < 10:  # First 10 rounds: cooperate
            return ax.Action.C
        elif defectors > cooperates:  # If the opponent defected more often, defect
            return ax.Action.D
        else:  # Otherwise, cooperate
            return ax.Action.C
