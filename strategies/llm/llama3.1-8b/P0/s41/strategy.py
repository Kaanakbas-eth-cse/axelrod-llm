import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        if self.history:
            my_last_action = self.history[-1]
            opponent_last_action = opponent.history[-1]
            if my_last_action == ax.Action.C and opponent_last_action == ax.Action.C:
                # Cooperate as long as opponent cooperates
                return ax.Action.C
            elif my_last_action == ax.Action.C and opponent_last_action == ax.Action.D:
                # Defect after opponent defects
                return ax.Action.D
            elif my_last_action == ax.Action.D and opponent_last_action == ax.Action.C:
                # Cooperate after opponent cooperated last turn
                return ax.Action.C
            elif my_last_action == ax.Action.D and opponent_last_action == ax.Action.D:
                # Cooperate after opponent defected last turn (with some probability)
                return ax.Action.C if self._random.random() < 0.1 else ax.Action.D
        else:
            # Start with cooperation
            return ax.Action.C
