import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not hasattr(self, 'history'):
            self.history = []
        if not hasattr(opponent, 'history'):
            opponent.history = []
        
        if len(self.history) < 2:
            if self._random.random() < 0.5:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
        
        last_round_self = self.history[-1]
        last_round_opponent = opponent.history[-1]
        
        if last_round_self == axelrod.Action.C and last_round_opponent == axelrod.Action.C:
            return axelrod.Action.C
        elif last_round_self == axelrod.Action.C and last_round_opponent == axelrod.Action.D:
            return axelrod.Action.D
        elif last_round_self == axelrod.Action.D and last_round_opponent == axelrod.Action.C:
            return axelrod.Action.D
        elif last_round_self == axelrod.Action.D and last_round_opponent == axelrod.Action.D:
            if self._random.random() < 0.5:
                return axelrod.Action.C
            else:
                return axelrod.Action.D
