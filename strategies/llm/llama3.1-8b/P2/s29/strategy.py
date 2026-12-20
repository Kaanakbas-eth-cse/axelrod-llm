import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self, name):
        super().__init__(name)

    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axelrod.Action.C  # First move is always cooperation
        my_history = self.history + [axelrod.Action.C] * (200 - len(self.history))
        opponent_history = opponent.history + [axelrod.Action.C] * (200 - len(opponent.history))
        if my_history.count(axelrod.Action.C) >= 100 and opponent_history.count(axelrod.Action.C) >= 100:
            return axelrod.Action.C  # If both players cooperate more than half the time, continue cooperating
        if my_history.count(axelrod.Action.C) < 50 and opponent_history.count(axelrod.Action.C) < 50:
            return axelrod.Action.D  # If neither player cooperates much, defect
        if my_history.count(axelrod.Action.C) >= 50 and opponent_history.count(axelrod.Action.C) < 50:
            return axelrod.Action.C  # If I cooperate more than them, keep cooperating
        return axelrod.Action.D  # Otherwise, defect
