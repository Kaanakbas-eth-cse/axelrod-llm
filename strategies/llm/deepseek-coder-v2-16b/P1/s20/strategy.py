import axelrod

class LLMStrategy(axelrod.Player):
    """
    A strategy that cooperates unless the opponent has defected in the last round.
    This strategy does not consider the opponent's history for the first 10 rounds.
    After 10 rounds, it looks at the opponent's last move and cooperates if the opponent
    has defected in the last two rounds, otherwise it defects.
    """
    def __init__(self):
        super().__init__()
    
    def strategy(self, opponent):
        if len(self.history) < 10:
            return axelrod.Action.C  # Cooperate in the first 10 rounds
        if 'D' in opponent.history[-2:]:  # Check the last two moves
            return axelrod.Action.D  # Defect if opponent has defected in the last two rounds
        return axelrod.Action.C  # Cooperate otherwise
