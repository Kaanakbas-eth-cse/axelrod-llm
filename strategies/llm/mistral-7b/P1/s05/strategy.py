from axelrod import Player, Action
import random, math

class LLMStrategy(Player):

 def strategy(self, opponent):
 history_length = 100
 if len(self.history) < history_length or len(opponent.history) < history_length:
 # If not enough history, cooperate at the start
 return Action.C

 cooperation_count = sum(1 for h in self.history[-history_length:] if h == opponent.history[-1] == Action.C)
 self_defection_count = sum(1 for h in self.history[-history_length:] if h == Action.D)
 opponent_defection_count = sum(1 for h in opponent.history[-history_length:] if h == Action.D)

 # Cooperate more often if opponent cooperates more and defects less
 if cooperation_count > (history_length - opponent_defection_count)/2 and self_defection_count < opponent_defection_count:
 return Action.C

 # Defect more often if opponent defects more and cooperates less
 if opponent_defection_count > (history_length - cooperation_count)/2 and self_defection_count > cooperation_count:
 return Action.D

 # Randomly decide when unsure
 return Action(math.floor(self._random.random() * 2))
