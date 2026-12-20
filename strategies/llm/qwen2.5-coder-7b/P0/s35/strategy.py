import axelrod

class LLMStrategy(axelrod.Player):
    name = "LLM Strategy"
    classifier = {
        'memory_depth': float('inf'),  # Does not depend on the history
        'stochastic': False,
        'long_run_time': False,
        'manipulates_opponent': False,
    }

    def __init__(self):
        super().__init__()
        self.copying = False
        self.copy_round = 100  # Start copying after 100 rounds

    def strategy(self, opponent):
        if len(self.history) < self.copy_round:
            return axelrod.Action.C  # Cooperate initially
        elif self.copying:
            return opponent.history[-1]  # Copy the opponent's last move
        else:
            if self._random.random() < 0.5:
                return axelrod.Action.C  # Cooperate with a 50% chance
            else:
                return axelrod.Action.D  # Defect with a 50% chance

    def receive_tournament_end(self):
        if self.total_plays >= self.copy_round:
            self.copying = True  # Start copying after the specified number of rounds
