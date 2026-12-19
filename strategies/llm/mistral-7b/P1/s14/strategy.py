from axelrod import Player, Action
import random

class LLMStrategy(Player):
    name = "LLM Strategy"

    def strategy(self, opponent):
        self._history = self.history
        opponent_history = opponent.history

        def last_action(player):
            return player[-1] if player else None

        def count_actions(player, action):
            count = 0
            for move in player:
                if move == action:
                    count += 1
            return count

        if len(self._history) >= 200 and len(opponent_history) >= 200:
            self_last_action = last_action(self._history)
            opponent_last_action = last_action(opponent_history)

            if self_last_action == Action.C and opponent_last_action == Action.C:
                self_count_C = count_actions(self._history, Action.C)
                opponent_count_C = count_actions(opponent_history, Action.C)
                self_count_D = count_actions(self._history, Action.D)
                opponent_count_D = count_actions(opponent_history, Action.D)

                if self_count_C > opponent_count_C and self_count_D < opponent_count_D:
                    return Action.D

        return Action.C
