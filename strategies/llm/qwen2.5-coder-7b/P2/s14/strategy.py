import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return axl.Action.C  # Start by cooperating
        else:
            return opponent.history[-1]  # Copy the opponent's previous move
