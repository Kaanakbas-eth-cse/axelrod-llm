from axelrod import Player, Action, Dictaction

class LLMStrategy(Player):
    name = "LLMStrategyCorrected"

    def strategy(self, opponent):
        history = self.history + opponent.history
        moves = [action for _, action in history]
        # Calculate frequency of Cooperate and Defect
        freq_c = moves.count(Action.C)
        freq_d = len(moves) - freq_c
        # If there are more Cooperate moves, Cooperate; otherwise, Defect
        if freq_c > freq_d:
            return Action.C
        else:
            return Action.D
