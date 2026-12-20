import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.opponent_history = []

    def strategy(self, opponent):
        if not self.opponent_history:
            return axelrod.Action.C  # Cooperate on the first move
        else:
            last_opponent_action = self.opponent_history[-1]
            return last_opponent_action  # Mirror the opponent's last action
