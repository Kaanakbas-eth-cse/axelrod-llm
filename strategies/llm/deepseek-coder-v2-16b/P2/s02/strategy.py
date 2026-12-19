import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if len(self.history) == 0:
            return axelrod.Action.C  # Cooperate on the first move
        elif len(opponent.history) == 0:
            return axelrod.Action.C  # Cooperate if opponent hasn't moved yet
        
        # Check if opponent has defected in the past
        if any(opponent_action == axelrod.Action.D for opponent_action in opponent.history):
            # If opponent has defected, retaliate with defect for a few rounds
            if len(self.history) < 3:
                return axelrod.Action.D
            else:
                # If opponent has defected multiple times, consider cooperation
                if sum(opponent_action == axelrod.Action.D for opponent_action in opponent.history) < 3:
                    return axelrod.Action.C
                else:
                    return axelrod.Action.D
        else:
            # If opponent has cooperated in the past, continue cooperation
            return axelrod.Action.C
