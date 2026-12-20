import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C
        else:
            # Simple strategy: always cooperate if the opponent has cooperated more than 50% of the time
            cooperation_rate = opponent.cooperations / len(opponent.history)
            return axelrod.Action.C if cooperation_rate > 0.5 else axelrod.Action.D
