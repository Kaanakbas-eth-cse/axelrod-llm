import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not opponent.history:
            return axelrod.Action.C
        else:
            last_opponent_action = opponent.history[-1]
            if last_opponent_action == axelrod.Action.D:
                # Randomly decide whether to defect or not
                if self._random.random() < 0.2:  # 20% chance to cooperate after defection
                    return axelrod.Action.C
                else:
                    return axelrod.Action.D
            else:
                return axelrod.Action.C

    def reset(self):
        super().reset()
