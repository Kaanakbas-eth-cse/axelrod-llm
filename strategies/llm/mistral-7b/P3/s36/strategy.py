from axelrod import Player, Action
import random
import math

class LLMStrategy(Player):

 def strategy(self, opponent):
 history = self.history + opponent.history

 # Calculate the average action for you and opponent
 your_avg = sum(action == Action.C for action in history[:-1]) / (len(history) - 1)
 opp_avg = sum(action == Action.C for action in history[1:]) / len(history)

 # Randomly decide action based on average actions and randomness
 if your_avg > opp_avg + 0.05 or your_avg > 0.5:
 return Action.C
 elif opp_avg < your_avg - 0.05 or opp_avg < 0.5:
 return Action.D
 else:
 return Action(random.random() < 0.2)  # 20% chance to randomly choose action
