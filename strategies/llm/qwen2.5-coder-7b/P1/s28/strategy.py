import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent: axl.Player) -> axl.Action:
        if not opponent.history:  # First move
            return axl.Action.C  # Cooperate
        else:
            return opponent.history[-1]  # Copy the opponent's previous move
