from axelrod import Player, Action
import math, random, copy

class LLMStrategy(Player):
    def __init__(self, ID):
        super().__init__(ID)
        self.history = []
        self.opponent_history = []
        self.cooperative_count = 0
        self.defensive_count = 0

    def strategy(self, opponent):
        self.history.append(self._random.random() > 0.05 and Action.C or Action.D)
        self.opponent_history.append(opponent.history[-1])

        if len(self.opponent_history) < 3:
            return self.history[-1]

        cooperative_opponent_count = sum(1 for action in self.opponent_history if action == Action.C)
        defensive_opponent_count = sum(1 for action in self.opponent_history if action == Action.D)

        cooperative_ratio = cooperative_opponent_count / len(self.opponent_history) if cooperative_opponent_count > 0 else 0
        defensive_ratio = defensive_opponent_count / len(self.opponent_history) if defensive_opponent_count > 0 else 0

        cooperative_response = cooperative_ratio > 0.7 or defensive_ratio < 0.3
        defensive_response = not cooperative_response

        cooperative_recent = sum(1 for action in self.history[-5:] if action == Action.C) > 2
        defensive_recent = sum(1 for action in self.history[-5:] if action == Action.D) > 2

        if cooperative_response and cooperative_recent:
            return Action.C
        elif defensive_response and defensive_recent:
            return Action.D
        elif cooperative_response and defensive_recent:
            return Action.D if self._random.random() > 0.5 else Action.C
        else:
            return self.history[-1]
