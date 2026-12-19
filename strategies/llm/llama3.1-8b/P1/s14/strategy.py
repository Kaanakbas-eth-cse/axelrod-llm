import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        my_past_actions = self.history
        opponent_past_actions = opponent.history
        if len(my_past_actions) < 2 or len(opponent_past_actions) < 2:
            return axelrod.Action.C
        else:
            recent_my_coop = my_past_actions[-2] == axelrod.Action.C
            recent_opponent_coop = opponent_past_actions[-2] == axelrod.Action.C
            return axelrod.Action.C if recent_my_coop and recent_opponent_coop else axelrod.Action.D
