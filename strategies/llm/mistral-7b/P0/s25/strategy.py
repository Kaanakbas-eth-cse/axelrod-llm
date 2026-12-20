from axelrod import Player, Action
import math
import random

class LLMStrategy(Player):

    def strategy(self, opponent):
        # Tit for Tat strategy: Cooperate on the first move, then mirror the opponent's last move
        if len(self.history) < 2:
            return Action.C
        else:
            last_action = self.history[-1] if len(self.history) > 0 else None
            last_opponent_action = opponent.history[-1] if len(opponent.history) > 0 else None
            if last_action is None or last_opponent_action is None:
                return Action.C
            else:
                return last_opponent_action
