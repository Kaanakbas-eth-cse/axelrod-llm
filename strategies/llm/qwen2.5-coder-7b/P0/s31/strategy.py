import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        # If opponent has cooperated more often than defected, or we have
        # a history of mutual cooperation, cooperate
        if (opponent.cooperations > opponent.defections or
                all(self.history[i] == 'C' and opponent.history[i] == 'C' for i in range(len(self.history)))):
            return axl.Action.C
        else:
            # Otherwise, defect
            return axl.Action.D
