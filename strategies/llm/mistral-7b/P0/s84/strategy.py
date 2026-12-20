from axelrod import Action, Player, OPPONENT, history

class LLMStrategy(Player):
    name = "LLM"

    def strategy(self, opponent):
        past_actions = self.history + opponent.history
        coop_count = sum(1 for action in past_actions if action == Action.C)

        if coop_count < 80:
            return Action.D
        else:
            return Action.C
