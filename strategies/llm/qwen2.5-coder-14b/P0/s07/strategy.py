import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        return opponent.history[-1]

# The strategy class is named LLMStrategy, inheriting from axelrod.Player.
# The strategy method checks the opponent's history. If the opponent has not moved yet, it cooperates.
# Otherwise, it mimics the opponent's last move (Tit for Tat).
