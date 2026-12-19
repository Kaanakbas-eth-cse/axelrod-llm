import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            # We start by cooperating
            return axelrod.Action.C

        last_opponent_action = opponent.history[-1]
        last_my_action = self.history[-1]

        if last_opponent_action == axelrod.Action.D and last_my_action == axelrod.Action.C:
            # We punish our opponent for defecting after we cooperated
            return axelrod.Action.D
        else:
            # Otherwise, we mirror our opponent's last action
            return last_opponent_action
