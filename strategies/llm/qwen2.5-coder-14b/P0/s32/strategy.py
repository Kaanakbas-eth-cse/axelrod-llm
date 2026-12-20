import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C
        else:
            # Mirror the opponent's last move
            last_move = opponent.history[-1]
            if self._random.random() < 0.05:
                # 5% chance to explore and defect
                return axelrod.Action.D
            else:
                return last_move

    def __repr__(self):
        return "LLMStrategy"
