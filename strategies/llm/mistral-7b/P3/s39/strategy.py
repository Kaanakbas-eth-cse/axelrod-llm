from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

    name = "LLM Corrected"
    version = (1, "corrected")

    def strategy(self, opponent):
        history_len = max(len(self.history), len(opponent.history))
        self_actions = self.history[-history_len:] if self.history else []
        opp_actions = opponent.history[-history_len:] if opponent.history else []

        def payoff(action1, action2):
            if action1 == Action.C and action2 == Action.C:
                return (3, 3)
            elif action1 == Action.C and action2 == Action.D:
                return (0, 5)
            elif action1 == Action.D and action2 == Action.C:
                return (5, 0)
            else:
                return (1, 1)

        def flipped_action(action):
            return Action(int(math.floor(random.uniform(0, 2)))) if random.uniform(0, 1) > 0.95 else action

        self_actions = [flipped_action(action) for action in self_actions]
        opp_actions = [flipped_action(action) for action in opp_actions]

        payoff_sum = sum([payoff(action1, action2) for action1, action2 in zip(self_actions, opp_actions)])
        avg_payoff = payoff_sum / history_len

        if avg_payoff <= 2:
            return Action.C
        else:
            return Action.D
