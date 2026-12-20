from axelrod import Player, Action
import math, random

class LLMStrategy(Player):

 def strategy(self, opponent):
 if not self.history or not opponent.history:
 return Action.C  # cooperate in the first round with no history

 def avg(self, lst):
 return sum(lst) / len(lst) if lst else 0

 def score(self):
 return sum(action == Action.C for action in self.history)

 def current_round(self):
 return len(self.history)

 def my_score_ratio(self):
 return self.score() / self.current_round() if self.current_round() else 0

 def opponent_score_ratio(self):
 return self.opponent.score() / self.opponent.current_round() if self.opponent.current_round() else 0

 def get_ratio_diff(self):
 return abs(self.my_score_ratio() - self.opponent_score_ratio())

 def get_avg_opponent_action(self):
 return self.avg([action for round_, action in opponent.history if round_ < self.current_round()])

 def get_round_to_defect(self):
 return math.ceil(self.get_ratio_diff() / (self.get_avg_opponent_action() + 0.1))

 def defect_threshold(self):
 return int(self.current_round() * 0.2)

 def strategy(self, opponent):
 if self.get_round_to_defect() <= self.current_round():
 return Action.D

 if self.current_round() <= self.defect_threshold():
 return Action.C

 if self.my_score_ratio() < self.opponent_score_ratio():
 return Action.D

 return Action.C
