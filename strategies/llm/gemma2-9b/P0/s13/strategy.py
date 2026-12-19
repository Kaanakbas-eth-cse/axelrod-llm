from axelrod import Player, Action
class LLMStrategy(Player):
    def strategy(self, opponent):
        if len(opponent.history) == 0:
            return Action.C
        recent_acts = opponent.history[-10:]
        coops = recent_acts.count(Action.C)
        return Action.C if coops / len(recent_acts) > 0.8 else Action.D
