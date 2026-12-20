from axelrod import Action, Player
import math, random

class LLMStrategy(Player):
    """
    LLM strategy: cooperate in the beginning, then switch to defecting as the match progresses.
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.switch_round = int(math.floor(len(self.history) / 2)) if len(self.history) > 0 else 0

    def strategy(self, opponent):
        """
        Choose action based on current round and opponent's past actions.
        """

        if self.turn % 2 == 0 and len(self.history) >= self.switch_round:
            # Cooperate on even turns if we've played more than half of the match
            if opponent.history[-1] == 'C':
                # Cooperate if opponent cooperated last turn
                return Action.C

        return Action.D
