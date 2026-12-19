import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Tit for Tat with a twist: defect if the opponent defected in the last round
        if len(opponent.history) > 0 and opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        else:
            return axelrod.Action.C
