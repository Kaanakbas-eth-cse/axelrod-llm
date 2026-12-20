import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not opponent.history:  # First move
            return axl.Action.C  # Cooperate
        if axl.Action.D in opponent.history:  # Opponent has defected
            return axl.Action.D  # Retaliate by defecting
        return axl.Action.C  # Otherwise, continue cooperating
