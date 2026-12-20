from axelrod import Player, Action
import random

class LLMStrategy(Player):

    name = "LLM Corrected"
    version = "1.0"

    def strategy(self, opponent):
        # Cooperate with all opponents except for a certain fraction 'p' of defectors
        p = 0.3  # adjustable parameter for the proportion of defects
        history_length = len(self.history) + len(opponent.history)
        self_defects = sum(1 for action in self.history if action == Action.D)
        opp_defects = sum(1 for action in opponent.history if action == Action.D)
        total_games_played = self_defects + opp_defects + history_length - min(self_defects, opp_defects)
        if total_games_played == 0:
            return Action.C  # initial action is cooperate
        num_defects = min(self_defects, opp_defects)
        if num_defects > int(p * total_games_played):
            # if more than the set proportion of both players have defected, defect as well
            return Action.D
        # otherwise, cooperate
        return Action.C
