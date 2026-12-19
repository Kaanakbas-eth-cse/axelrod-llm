import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        my_history = self.history[len(opponent.history):len(opponent.history)+1]
        if len(my_history) == 1 and my_history[0] == axelrod.Action.C:
            # if my last action was cooperate, cooperate
            return axelrod.Action.C
        elif len(my_history) == 1 and my_history[0] == axelrod.Action.D:
            # if my last action was defect, defect
            return axelrod.Action.D
        elif len(opponent.history) == 1:
            # if opponent's last action was cooperate, cooperate
            return axelrod.Action.C
        elif len(opponent.history) >= 2:
            # if opponent defected last turn and cooperated before that, defect
            if opponent.history[-2] == axelrod.Action.D and opponent.history[-1] == axelrod.Action.C:
                return axelrod.Action.D
            # if opponent defected and cooperated before that more than 2 turns ago, cooperate
            elif len(opponent.history) > 2 and opponent.history[-2] == axelrod.Action.D and opponent.history[-3] == axelrod.Action.C:
                return axelrod.Action.C
        # if none of the above conditions are met, cooperate
        return axelrod.Action.C
