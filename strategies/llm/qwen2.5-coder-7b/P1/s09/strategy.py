import axelrod as axl

class LLMStrategy(axl.Player):
    name = "Copy with Mutation"
    
    def strategy(self, opponent):
        if not opponent.history:  # If opponent has no moves, cooperate
            return axl.Action.C
        # Copy the opponent's last move with probability 0.95, otherwise defect
        if self._random.random() < 0.95:
            return opponent.history[-1]
        else:
            return axl.Action.D
