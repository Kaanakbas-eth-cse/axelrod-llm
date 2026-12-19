import axelrod

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.flip_probability = 0.05

    def strategy(self, opponent):
        # Start by cooperating
        if len(self.history) == 0:
            return axelrod.Action.C
        
        # Determine the opponent's last action accounting for the flip probability
        last_action = opponent.history[-1]
        if self._random.random() < self.flip_probability:
            last_action = axelrod.Action.D if last_action == axelrod.Action.C else axelrod.Action.C
        
        # Mirror the opponent's last action (Tit-for-Tat)
        return last_action
