from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):

    def strategy(self, opponent):
        self.responses = self.history + [opponent.current_action()]
        self.responses_count = len(self.responses)

        if self.responses_count < 15:
            return Action.C

        previous_coop_count = self.responses_count - self.responses_count % 15
        previous_coop_actions = self.responses[0:previous_coop_count]
        previous_def_actions = self.responses[previous_coop_count:]

        cooperate_scores = [sum([1 if action == Action.D else 3 for action in zip(previous_coop_actions[i:], opponent.history[i:])]) for i in range(math.ceil(self.responses_count / 15))]
        defect_scores = [sum([1 if action == Action.C else 5 for action in zip(previous_def_actions[i:], opponent.history[i:])]) for i in range(math.floor(self.responses_count / 15) + 1)]

        if sum(cooperate_scores) > sum(defect_scores):
            return Action.C
        else:
            return Action.D
