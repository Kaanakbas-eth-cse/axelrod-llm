import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If opponent has always cooperated, I will always cooperate as well
        if len(opponent.history) == len(self.history) and all(action == axelrod.Action.C for action in opponent.history):
            return axelrod.Action.C

        # If opponent has always defected, I will always defect as well
        if len(opponent.history) == len(self.history) and all(action == axelrod.Action.D for action in opponent.history):
            return axelrod.Action.D

        # Otherwise, I will choose to cooperate with a 60% chance and defect with 40% chance
        # This balances the risk of defecting against an opponent who has defected before
        # with the potential reward of cooperating with an opponent who has cooperated before
        return axelrod.Action.C if self._random.random() < 0.6 else axelrod.Action.D
