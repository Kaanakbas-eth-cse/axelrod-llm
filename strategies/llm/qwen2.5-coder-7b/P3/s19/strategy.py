import axelrod as axl

class LLMStrategy(axl.Player):
    def __init__(self):
        super().__init__()
        self.grim_state = False  # Start by cooperating

    def strategy(self, opponent):
        if not self.grim_state:
            # Cooperate with probability 0.95
            if self._random.random() < 0.95:
                return axl.Action.C
            else:
                return axl.Action.D
        else:
            # Defect
            return axl.Action.D

    def receive_match_attributes(self, match_attributes):
        # Check if the opponent has defected before
        if match_attributes['opponent_history'] and axl.Action.D in match_attributes['opponent_history']:
            self.grim_state = True
