from axelrod import Action, Player

class LLMStrategy(Player):
    """ LLMStrategy for the iterated prisoner's dilemma game """

    name = "LLM"
    version = "1.0"

    def strategy(self, opponent):
        """ Returns C or D based on history """
        history_length = min(len(self.history), len(opponent.history))

        if history_length > 200:
            history_length = 200

        coop_count_self = sum(1 for action in self.history[-history_length:] if action == Action.C)
        coop_count_opponent = sum(1 for action in opponent.history[-history_length:] if action == Action.C)

        if coop_count_self >= coop_count_opponent + 5:
            return Action.D
        elif coop_count_opponent >= coop_count_self + 5:
            return Action.C
        else:
            return Action.C if self._random.random() > 0.5 else Action.D
