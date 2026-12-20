from axelrod import Player, Action
import random

class LLMStrategy(Player):

    def __init__(self, name='LLMStrategy'):
        super().__init__(name=name)

    def strategy(self, opponent):
        self.history = self.history or []
        opponent_history = opponent.history or []

        # Your strategy here. For example: Always cooperate in the first 100 rounds.
        if len(self.history) < 200:
            return Action.C
        else:
            # Let's use a Tit-for-Tat strategy for the remaining rounds
            tit_for_tat = [Action.C] * 200
            for i in range(len(self.history) - 199):
                if self.history[i] == opponent_history[i]:
                    tit_for_tat[i + 199] = self.history[i]
                else:
                    tit_for_tat[i + 199] = not self.history[i]
            return tit_for_tat[-1]
