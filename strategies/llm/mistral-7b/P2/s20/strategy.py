from axelrod import Player, Action

class LLMStrategy(Player):
    name = "LLM Strategy"

    def strategy(self, opponent):
        # Cooperate in the beginning, then switch to responding to the opponent's strategy
        if len(self.history) < 200:
            return Action.C

        # Determine the opponent's strategy based on the number of cooperative actions
        num_coop = sum(action == Action.C for action in opponent.history[-100:])
        if num_coop > len(opponent.history) // 2:
            return Action.C
        else:
            return Action.D
