from axelrod import Player, Action
import math, random, copy

class CoopEvolver(Player):
    name = "CoopEvolver"
    version = [1, 0]

    def strategy(self, opponent):
        self_history = self.history[1:]  # excluding the initial action
        opponent_history = opponent.history[1:]

        def get_cooperation_rate(history):
            count_c = history.count(Action.C)
            return count_c / len(history)

        cooperation_rate_self = get_cooperation_rate(self_history)
        cooperation_rate_opponent = get_cooperation_rate(opponent_history)

        # Prioritize cooperation
        if cooperation_rate_opponent > cooperation_rate_self:
            return Action.C

        # Switch to competition if opponent is uncooperative
        if cooperation_rate_opponent < 0.3:
            return Action.D

        # Otherwise, cooperate if the opponent has been cooperative more often
        if cooperation_rate_opponent > cooperation_rate_self:
            return Action.C

        # Otherwise, mimic the opponent's last action
        return self._random.random() > 0.3 and self._random.random() > opponent.last_action_probability(Action.D) and Action.C
