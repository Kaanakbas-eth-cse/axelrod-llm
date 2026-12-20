import axelrod as axl

class LLMStrategy(axl.Player):
    """
    A strategy for the iterated prisoner's dilemma that values mutual cooperation.
    This strategy is based on a simple tit-for-tat approach with a small probability
    of randomizing to avoid exploitation by uncooperative strategies.
    """
    
    def strategy(self, opponent: axl.Player) -> axl.Action:
        if not self.history or not opponent.history:
            return axl.Action.C  # First move is always cooperate
        elif opponent.history[-1] == axl.Action.D:
            return axl.Action.D  # Defect if opponent defects
        else:
            # Randomly switch between cooperate and defect with a small probability
            if self._random.random() < 0.1:
                return axl.Action.D if self.history[-1] == axl.Action.C else axl.Action.C
            return self.history[-1]  # Otherwise, copy the opponent's last action
