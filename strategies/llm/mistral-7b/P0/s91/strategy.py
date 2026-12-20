from axelrod import Player, Action

class LLMStrategy(Player):
    def __init__(self, identifier=None, name='LLM', **kwargs):
        super().__init__(identifier=identifier, name=name, **kwargs)

    def strategy(self, opponent):
        # Randomly cooperate or defect based on the proportion of past cooperative actions
        past_cooperative_actions = sum(self.history[-200:] + opponent.history[-200:]) / (2 * len(self.history[-200:]))
        if past_cooperative_actions > 0.6:
            return Action.C
        else:
            return Action.D
