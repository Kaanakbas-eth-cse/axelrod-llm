import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Calculate the frequency of the opponent's last action
        last_opponent_action = opponent.history[-1] if len(opponent.history) > 0 else None
        opponent_last_action_freq = 1 if last_opponent_action == axelrod.Action.D else 0

        # Calculate the frequency of the opponent's last two actions
        if len(opponent.history) > 1:
            last_two_opponent_actions = opponent.history[-2:]
            opponent_last_two_actions_freq = 1 if (last_two_opponent_actions[0] == axelrod.Action.D and
                                                  last_two_opponent_actions[1] == axelrod.Action.D) else 0
        else:
            opponent_last_two_actions_freq = 0

        # Calculate the probability of defecting based on the frequencies
        prob_defect = (opponent_last_action_freq + 0.1 * opponent_last_two_actions_freq) / (len(opponent.history) + 1)

        # Defect with probability prob_defect, otherwise cooperate
        if random.random() < prob_defect:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
