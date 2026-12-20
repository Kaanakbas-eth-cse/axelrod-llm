import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # If my opponent has played at least one round and I haven't, I'll cooperate to start
        if len(opponent.history) >= 1 and len(self.history) == 0:
            return ax.Action.C

        # Count the number of times I've cooperated and defected against my opponent
        coop_count = self.history.count(ax.Action.C)
        def_count = len(self.history) - coop_count

        # Count the number of times my opponent has cooperated and defected
        opponent_coop_count = len(opponent.history) - opponent.history.count(ax.Action.D)
        opponent_def_count = opponent.history.count(ax.Action.D)

        # Flip a random number between 0 and 1 to decide my action
        rand = self._random.random()
        if rand < 0.05:  # 5% chance to flip
            if self.history:  # if history is not empty, flip an action
                action_index = random.randint(0, len(self.history) - 1)
                if self.history[action_index] == ax.Action.C:
                    return ax.Action.D
                else:
                    return ax.Action.C
            else:  # if history is empty, cooperate
                return ax.Action.C

        # Calculate my payoff for the last round
        if self.history:  # if history is not empty
            last_move = self.history[-1]
            if opponent.history:  # if opponent's history is not empty
                if opponent.history[-1] == ax.Action.C:  # if opponent cooperated
                    if last_move == ax.Action.C:
                        if len(self.history) < 20:  # if we haven't played many rounds yet, defect
                            return ax.Action.D
                        else:  # otherwise, cooperate
                            return ax.Action.C
                    else:  # if I defected, always cooperate
                        return ax.Action.C
                elif opponent.history[-1] == ax.Action.D:  # if opponent defected
                    if last_move == ax.Action.C:
                        return ax.Action.C
                    else:
                        if opponent_coop_count < 5 or opponent_def_count < 5:
                            return ax.Action.D
                        else:  # otherwise, cooperate
                            return ax.Action.C
            else:  # if opponent's history is empty, always cooperate
                return ax.Action.C
        else:  # if history is empty, always cooperate
            return ax.Action.C
