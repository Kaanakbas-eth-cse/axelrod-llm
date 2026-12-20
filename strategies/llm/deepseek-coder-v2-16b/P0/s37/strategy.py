import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C  # Cooperate on the first move
        opponent_history = opponent.history
        if len(opponent_history) >= 2:
            # Check the last two moves
            last_two_moves = opponent_history[-2:]
            if last_two_moves == [axelrod.Action.C, axelrod.Action.C]:
                return axelrod.Action.C  # Cooperate if opponent cooperated the last two times
            if last_two_moves == [axelrod.Action.D, axelrod.Action.D]:
                return axelrod.Action.D  # Defect if opponent defected the last two times
        return axelrod.Action.C  # Cooperate otherwise
