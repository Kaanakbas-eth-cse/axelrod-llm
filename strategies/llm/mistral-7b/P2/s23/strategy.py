from axelrod import Action, Player

class LLMStrategy(Player):

    def __init__(self, name='LLM', description='Strategy that values mutual cooperation.', **kwargs):
        super().__init__(name=name, description=description, **kwargs)

    def strategy(self, opponent):
        history_length = max(len(self.history), len(opponent.history))
        if history_length < 200:
            return Action.C

        cooperation_count = sum(1 for action in self.history[-200:] if action == Action.C)
        opponent_cooperation_count = sum(1 for action in opponent.history[-200:] if action == Action.C)

        self_cooperation_rate = cooperation_count / history_length if history_length > 0 else 0
        opponent_cooperation_rate = opponent_cooperation_count / history_length if history_length > 0 else 0

        if self_cooperation_rate > 0.6 and opponent_cooperation_rate > 0.6:
            return Action.C
        elif self._random.random() < 0.5:
            return Action.C
        else:
            return Action.D
