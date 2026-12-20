from axelrod import Action, Player

class LLMStrategy(Player):
    """LLM Strategy for Iterated Prisoner's Dilemma"""

    name = "LLM"
    version = [1, 0]

    def strategy(self, opponent):
        """Choose action C or D based on history"""
        own_history = self.history[0]
        opponent_history = opponent.history[1]

        if len(own_history) > 200:
            own_history = own_history[-200:]

        if len(opponent_history) > 200:
            opponent_history = opponent_history[-200:]

        count_own_cooperation = sum(1 for action in own_history if action == Action.C)
        count_opponent_cooperation = sum(1 for action in opponent_history if action == Action.C)

        # Cooperate more often when opponent has cooperated more
        cooperate_probability = count_opponent_cooperation / (count_own_cooperation + count_opponent_cooperation)

        return Action.C if self._random.random() < cooperate_probability else Action.D
