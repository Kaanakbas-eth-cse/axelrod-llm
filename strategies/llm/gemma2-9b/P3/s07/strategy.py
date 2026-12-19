from axelrod import Action, Player

class LLMStrategy(Player):
    def strategy(self, opponent):
        coop_count = sum(1 for a in opponent.history if a == Action.C)
        defect_count = sum(1 for a in opponent.history if a == Action.D)
        if coop_count > defect_count:
            return Action.C
        else:
            return Action.D
