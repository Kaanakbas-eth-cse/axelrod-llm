import axelrod as axl
import random

class LLMStrategy(axl.Player):
    name = "LLM Strategy"
    classifier = {
        'memory_depth': float('inf'),
        'stochastic': True,
        'long_run_time': False,
        'manipulates_state': False,
        'manipulates_opponent_state': False
    }

    def strategy(self, opponent):
        if not self.history:
            return axl.Action.C  # Start by cooperating
        if opponent.defections == 0:
            return axl.Action.C  # Cooperate if the opponent has never defected
        if self.defections == 0 and opponent.cooperations == 1:
            return axl.Action.D  # Defect if the opponent cooperated once after my first turn
        if self._random.random() < 0.05:
            return axl.Action.C if self._random.random() < 0.5 else axl.Action.D  # 5% chance to flip the action
        return opponent.history[-1]  # Otherwise, mimic the opponent's last move
