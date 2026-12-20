import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # If we have seen at least 4 actions from the opponent, we have enough information to play.
        if len(opponent.history) >= 4:
            # If the opponent always plays defect, we also play defect to get a payoff of 1.
            if opponent.history[-4:] == ['D', 'D', 'D', 'D']:
                return ax.Action.D
            # If the opponent always plays cooperate, we play defect to get a payoff of 5.
            elif opponent.history[-4:] == ['C', 'C', 'C', 'C']:
                return ax.Action.D
            # If the opponent played cooperate in the last round, we also play cooperate to get a payoff of 3.
            elif opponent.history[-1] == ax.Action.C:
                return ax.Action.C
            # If the opponent played defect in the last round, we play defect to get a payoff of 5.
            else:
                return ax.Action.D
        # If we have seen less than 4 actions from the opponent, we do not have enough information to play.
        else:
            return ax.Action.C
