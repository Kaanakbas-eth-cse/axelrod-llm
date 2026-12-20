import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not hasattr(self, 'opponent_actions'):
            self.opponent_actions = []
        
        # if there are less than 2 past actions, start with cooperation
        if len(self.opponent_actions) < 2:
            return axelrod.Action.C
        
        # mirror the opponent's last action
        else:
            return self.opponent_actions[-1]
