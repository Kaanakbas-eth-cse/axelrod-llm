import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C  # Cooperate on the first move
        if len(opponent.history) >= 10:  # Consider opponent's last 10 moves
            opponent_last_10 = opponent.history[-10:]
            if opponent_last_10.count(axelrod.Action.D) / len(opponent_last_10) > 0.7:
                return axelrod.Action.D  # Defect if opponent defects 70% of the time in last 10 moves
        return axelrod.Action.C  # Cooperate otherwise
