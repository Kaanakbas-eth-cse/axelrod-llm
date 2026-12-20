from axelrod import Action, Player
import math, random

class LLMStrategy(Player):
    name = "LLM Strategy"
    version = "1.0"

    def strategy(self, opponent):
        history = self.history + opponent.history
        total_actions = len(history)
        flipped_actions = math.ceil(total_actions * 0.05)

        # calculate flipped actions for opponent and self
        opp_flipped = 0 if flipped_actions < len(opponent.history) else flipped_actions
        self_flipped = 0 if flipped_actions < len(self.history) else flipped_actions

        # remove flipped actions from history
        for _ in range(opp_flipped):
            opponent.history.pop(random.randint(0, len(opponent.history)-1))
        for _ in range(self_flipped):
            self.history.pop(random.randint(0, len(self.history)-1))

        # use random strategy based on remaining actions
        action = Action.C if random.random() > 0.5 else Action.D
        return action
