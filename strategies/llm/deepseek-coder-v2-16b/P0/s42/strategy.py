import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        if not hasattr(self, 'history'):
            self.history = []
        if not hasattr(opponent, 'history'):
            opponent.history = []
        
        self.history.append(axelrod.Action.C)  # Cooperate by default
        if opponent.history:
            if opponent.history[-1] == axelrod.Action.C:
                if random.random() < 0.9:  # 90% chance to cooperate if opponent cooperates last round
                    return axelrod.Action.C
            else:
                return axelrod.Action.D  # Defect if opponent defected last round
        return axelrod.Action.C  # Cooperate if no history
