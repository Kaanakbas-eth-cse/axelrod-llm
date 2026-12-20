import axelrod as axl
import random

class LLMStrategy(axl.Player):
    def strategy(self, opponent):
        if not hasattr(self, 'history'):
            return axl.Action.C
        if random.random() < 0.1:  # With a small probability, do a random action
            return axl.Action.C if random.random() < 0.5 else axl.Action.D
        opponent_history = opponent.history
        if len(opponent_history) < 2:
            return axl.Action.C
        last_actions = opponent_history[-2:]
        if last_actions == [axl.Action.C, axl.Action.C]:
            return axl.Action.C
        elif last_actions == [axl.Action.C, axl.Action.D]:
            return axl.Action.D
        elif last_actions == [axl.Action.D, axl.Action.C]:
            return axl.Action.D
        else:  # last_actions == [axl.Action.D, axl.Action.D]
            return axl.Action.C
