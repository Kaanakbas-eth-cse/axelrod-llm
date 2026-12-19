from axelrod import Player, Action, History

class LLMStrategy(Player):
    name = "LLM_Corrected"

    def strategy(self, opponent):
        if self.number_of_rounds == 1:
            # Cooperate in the first round
            return Action.C

        # Keep track of the number of cooperative and defection moves from both players
        self_coop_count, self_def_count = sum([action == Action.C for action in self.history[-10:]]), sum([action == Action.D for action in self.history[-10:]])
        opponent_coop_count, opponent_def_count = sum([action == Action.C for action in opponent.history[-10:]]), sum([action == Action.D for action in opponent.history[-10:]])

        # If both players have cooperated a lot, continue cooperating
        if (self_coop_count > self_def_count) and (opponent_coop_count > opponent_def_count):
            return Action.C

        # If the opponent has defected a lot, defect as well
        if opponent_def_count > opponent_coop_count:
            return Action.D

        # If the opponent's history is unclear, use randomness to decide
        else:
            if self._random.random() < 0.5:
                return Action.C
            else:
                return Action.D
