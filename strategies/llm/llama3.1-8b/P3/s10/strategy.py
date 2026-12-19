import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # Calculate probabilities for each possible action
        p_cooperate = self._calculate_cooperate_probability(opponent)
        p_defect = 1 - p_cooperate

        # Draw a random number between 0 and 1
        r = self._random.random()

        # Play C if the random number is less than the probability of cooperating
        if r < p_cooperate:
            return ax.Action.C
        else:
            return ax.Action.D

    def _calculate_cooperate_probability(self, opponent):
        # Calculate the probability of the opponent playing C
        if opponent.history:
            opponent_last_move = opponent.history[-1]
        else:
            opponent_last_move = ax.Action.C  # assume the opponent starts by cooperating

        # Take into account the error probability
        prob_opponent_cooperates = (opponent_last_move == ax.Action.C) * (1 - 0.05) + \
                                   (opponent_last_move == ax.Action.D) * 0.05

        # Calculate the probability of the opponent playing C in the previous 10 moves
        prob_opponent_cooperated_10_times = sum(1 for i in opponent.history[-10:] if i == ax.Action.C) / 10

        # Calculate the probability of playing C
        p_cooperate = prob_opponent_cooperates * (3 + 0.95 * prob_opponent_cooperated_10_times - 0.05 * prob_opponent_cooperated_10_times)
        return p_cooperate
