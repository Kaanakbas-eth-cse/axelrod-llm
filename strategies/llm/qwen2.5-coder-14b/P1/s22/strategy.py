import axelrod
import random

class LLMStrategy(axelrod.Player):
    def __init__(self):
        super().__init__()
        self.memory_length = 10
        self.cycle_length = 3
        self.cycle_history = []
        self.randomness = 0.1

    def strategy(self, opponent):
        if not self.history:
            return axelrod.Action.C
        
        # Check for cycles
        self.cycle_history.append(opponent.history[-1])
        if len(self.cycle_history) > self.cycle_length:
            self.cycle_history.pop(0)
            if self.cycle_history == self.cycle_history[:self.cycle_length//2] * 2:
                # Detected a cycle, defect
                return axelrod.Action.D
        
        # Tit-for-tat with randomness
        if random.random() < self.randomness:
            return random.choice([axelrod.Action.C, axelrod.Action.D])
        else:
            return opponent.history[-1]

    def reset(self):
        super().reset()
        self.cycle_history = []
