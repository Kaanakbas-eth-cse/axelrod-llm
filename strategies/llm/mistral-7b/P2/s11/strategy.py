from axelrod import Action, Player

class LLMStrategy(Player):
    name = "LLMStrategyCorrected"

    def strategy(self, opponent):
        # Cooperate when the total number of opponents' previous defections is less than the number of cooperations
        cooperations = sum(1 for action in opponent.history if action == Action.C)
        defections = sum(1 for action in opponent.history if action == Action.D)
        if cooperations > defections:
            return Action.C
        # Otherwise, defect
        return Action.D
