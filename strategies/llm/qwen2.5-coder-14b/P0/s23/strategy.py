import axelrod

class LLMStrategy(axelrod.Player):
    """A strategy that cooperates on the first move and then follows Tit for Tat logic."""

    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        else:
            return opponent.history[-1]

# Example usage (for testing purposes only, not part of the submitted code):
# player1 = LLMStrategy()
# player2 = LLMStrategy()
# match = axelrod.Match(players=[player1, player2], turns=5)
# print(match.play())
