import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Use the generator provided by Axelrod
        if self._random.random() < 0.05:
            # With probability 0.05, flip the action
            return axelrod.Action.C if opponent.action == axelrod.Action.D else axelrod.Action.D
        
        # Otherwise, choose the action based on the previous round's outcome
        if len(self.history) == 0:
            return axelrod.Action.C  # Start with Cooperate
        
        # Check the last action of both players
        last_action_opponent = opponent.action
        last_action_self = self.action
        
        # Simple strategy: Cooperate if the opponent cooperated last round, otherwise defect
        if last_action_opponent == axelrod.Action.C:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
