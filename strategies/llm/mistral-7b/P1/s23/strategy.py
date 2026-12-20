from axelrod import Action, Player

class LLMStrategy(Player):
    def __init__(self, name="LLMStrategy", **kwargs):
        super().__init__(name=name, **kwargs)

    def strategy(self, opponent):
        self_history = [action for action, _ in self.history]
        opponent_history = [action for action, _ in opponent.history]

        if self.num_rounds < 200:
            # Randomly cooperate or defect at the start of the game
            if self._random.random() < 0.5:
                return Action.C
            else:
                return Action.D

        # Keep track of the ratio of cooperation in the last 50 moves
        last_50_moves = self_history[-50:] + opponent_history[-50:]
        cooperation_ratio = sum([action == Action.C for action in last_50_moves]) / 100

        # Cooperate more often if the opponent cooperated more
        if cooperation_ratio > 0.6:
            return Action.C
        elif self._random.random() < (cooperation_ratio * 2):
            return Action.C
        else:
            return Action.D
