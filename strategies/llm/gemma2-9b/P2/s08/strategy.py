from axelrod import Player, Action

class LLMStrategy(Player):
    def strategy(self, opponent):
        if len(self.history) == 0 or len(opponent.history) == 0:
            return Action.C  
        last_opponent_action = opponent.history[-1]
        if last_opponent_action == Action.D:
            return Action.D
        return Action.C
