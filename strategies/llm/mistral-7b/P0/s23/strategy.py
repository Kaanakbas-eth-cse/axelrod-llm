from axelrod import Action, Player, OPPONENT, History

class LLMStrategy(Player):
    name = "Tit for Tat"

    def strategy(self, opponent):
        if self.number_of_rounds == 1:
            return Action.C

        last_action = opponent.history[-1]
        if self.history[-1] != last_action:
            return Action.D

        return last_action
