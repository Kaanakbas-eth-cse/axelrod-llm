import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not hasattr(opponent, "history"):
            return axelrod.Action.C
        if len(opponent.history) < 2:
            return axelrod.Action.C
        # Tit for Tat with a twist: defects if the opponent defected in the last round
        if opponent.history[-1] == axelrod.Action.D:
            return axelrod.Action.D
        return axelrod.Action.C
