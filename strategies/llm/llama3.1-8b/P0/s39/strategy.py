import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            # Initialize with a cooperative action
            return axelrod.Action.C
        elif len(opponent.history) == 1:
            # If opponent has only played once, mirror their action
            return opponent.history[0]
        else:
            # Calculate the probability of defecting based on the opponent's history
            num_defections = len([action for action in opponent.history if action == axelrod.Action.D])
            if self._random.random() < 0.1:
                # Occasionally defect with a small probability
                return axelrod.Action.D
            elif num_defections > 1:
                # If the opponent has defected multiple times, defect
                return axelrod.Action.D
            else:
                # Mirror the opponent's last action
                return opponent.history[-1]
