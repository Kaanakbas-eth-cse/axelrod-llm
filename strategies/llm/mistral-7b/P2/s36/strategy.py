from axelrod import Action, Player

class LLMStrategy(Player):
    def __init__(self, id):
        super().__init__(id='LLM', name='Logical Love-Mimic')

    def strategy(self, opponent):
        history = self.history + opponent.history
        if len(history) < 2:
            return Action.C  # cooperate in the first 2 rounds

        cooperative_moves = history.count(Action.C)
        total_moves = len(history)

        if cooperative_moves >= total_moves - 1:  # if opponent has cooperated more than not
            return Action.C  # continue cooperating
        elif self._random.random() < 0.2:  # with 20% chance, defect if opponent has not been very cooperative
            return Action.D
        else:
            return Action.C  # continue cooperating with 80% probability
