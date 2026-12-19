import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        """
        Our strategy: Randomized Tit for Tat with Mistake Handling

        We cooperate on the first move, and then mirror our opponent's previous action.
        However, we have a 5% chance of flipping our action (cooperating or defecting)
        due to a mistake. If we've made a mistake before and our opponent cooperated,
        we are more likely to cooperate on the next turn to make up for the mistake.
        """
        # If we've never interacted before, cooperate on the first move
        if len(self.history) == 0:
            return ax.Action.C
        # Otherwise, mirror our opponent's previous action
        else:
            last_opponent_action = opponent.history[-1]
            my_last_action = self.history[-1]

            # If we made a mistake last turn and our opponent cooperated, we're more likely to cooperate
            if last_opponent_action == ax.Action.C and my_last_action == ax.Action.D:
                flip_prob = 0.2
            # Otherwise, we stick to our Tit for Tat policy
            else:
                flip_prob = 0.05

            # Randomly decide whether to flip our action
            if self._random.random() < flip_prob:
                return ax.Action.D if last_opponent_action == ax.Action.C else ax.Action.C
            else:
                return last_opponent_action
