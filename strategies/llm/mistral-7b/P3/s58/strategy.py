from axelrod import Player, Action
import random, math

class LLMStrategy(Player):

    name = "LLM Corrected"

    def strategy(self, opponent):
        history_length = min(len(self.history), len(opponent.history))
        self_actions = [action for _, action in self.history[-history_length:]]
        opponent_actions = [action for _, action in opponent.history[-history_length:]]
        mutual_cooperation = sum(1 for a, o in zip(self_actions, opponent_actions) if a == o == Action.C)

        def flip(prob):
            return 1 if random.random() < prob else 0

        def adjusted_mutual_cooperation(mutual, total_rounds):
            if total_rounds == 0:
                return 0
            else:
                return mutual / total_rounds

        self_random_flips = sum(flip(0.05) for _ in self_actions)
        opponent_random_flips = sum(flip(0.05) for _ in opponent_actions)

        mutual_cooperation_rate = adjusted_mutual_cooperation(mutual_cooperation, history_length)
        self_cooperation_rate = adjusted_mutual_cooperation(len(self_actions) - self_random_flips, history_length)
        opponent_cooperation_rate = adjusted_mutual_cooperation(len(opponent_actions) - opponent_random_flips, history_length)

        cooperation_gap = self_cooperation_rate - opponent_cooperation_rate

        if mutual_cooperation_rate > 0.7 and cooperation_gap > 0.2:
            return Action.D
        elif mutual_cooperation_rate < 0.3 and cooperation_gap < -0.2:
            return Action.C
        else:
            return Action.C
