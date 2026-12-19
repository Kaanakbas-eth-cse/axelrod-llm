from axelrod import Player, Action
import random

class LLMStrategy(Player):

    def __init__(self, identifier=None, name='LLM', version='1.0'):
        super().__init__(identifier=identifier, name=name, version=version)

    def strategy(self, opponent):
        if not self.history or len(self.history) < 2:
            return Action.C

        last_opponent_action = opponent.history[-1] if opponent.history else None
        last_self_action = self.history[-1] if self.history else None

        # First interaction with the opponent
        if last_opponent_action is None or last_self_action is None:
            return Action.C

        # If the opponent cooperated in the last interaction, cooperate as well
        if last_opponent_action == Action.C:
            return Action.C

        # If the opponent defected in the last interaction and we cooperated in the last-to-last interaction, defect
        if last_opponent_action == Action.D and last_self_action == Action.C:
            return Action.D

        # In all other cases, cooperate
        return Action.C
