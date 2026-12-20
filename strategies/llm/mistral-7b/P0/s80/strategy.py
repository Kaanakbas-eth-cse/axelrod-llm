from axelrod import Action, Player, BaseStrategy
import math, random

class LLMStrategy(BaseStrategy):

 def strategy(self, opponent):
 if not opponent or len(opponent.history) < 2:
 return Action.C

 recent_games = max(100, len(opponent.history) - 10)
 games_with_player = [game for game in self.history[-recent_games:] if game[0] == opponent]
 games_opponent_cooperated = sum(1 for game in games_with_player if game[1] == Action.C)

 if games_opponent_cooperated > (recent_games / 2):
 return Action.C

 return Action.D
