import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.intended_actions = []

    def strategy(self, opponent):
        if not self.history:
            self.intended_actions.append(axelrod.Action.C)
            return axelrod.Action.C
        
        last_round_intended = self.intended_actions[-1]
        last_round_actual = opponent.history[-1]
        
        # Determine the actual action that was intended
        if last_round_actual != last_round_intended and self._random.random() < 0.05:
            # If the action was flipped, correct the intended action
            self.intended_actions[-1] = axelrod.Action.D if last_round_intended == axelrod.Action.C else axelrod.Action.C
        
        # Mirror the opponent's last actual action
        intended_action = last_round_actual
        self.intended_actions.append(intended_action)
        return intended_action
