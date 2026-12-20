from axelrod import Action, Player

class LLMStrategy(Player):

    name = "LLM Strategy"
    version = "1.0"

    def __init__(self, deterministic=False):
        super().__init__(deterministic=deterministic)
        self.num_coop = 0
        self.num_defect = 0
        self.num_opponent_coop = 0
        self.num_opponent_defect = 0

    def strategy(self, opponent):
        self.num_coop += 1 if self.history[-1] == Action.C else self.num_defect += 1
        self.num_opponent_coop += 1 if opponent.history[-1] == Action.C else self.num_opponent_defect += 1

        cooperate_ratio = (self.num_coop + self.num_opponent_defect) / (self.num_coop + self.num_defect + self.num_opponent_coop + self.num_opponent_defect)

        if cooperate_ratio >= 0.6:
            return Action.C
        else:
            return Action.D
