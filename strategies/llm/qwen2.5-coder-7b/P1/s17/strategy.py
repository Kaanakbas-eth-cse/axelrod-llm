import axelrod as axl

class LLMStrategy(axl.Player):
    name = "Tit-for-Tat with Random Breaks"
    classifier = {
        "memory_depth": 1,  # The memory depth of the player
        "stochastic": True,  # Does the player make random decisions?
        "inspects_opponent_history": True,  # Does the player look at the opponent's moves?
        "long_run_time": False,  # Is the strategy computationally expensive?
        "manipulates_state": False,  # Does the player change the game rules?
        "manipulates_actions": False,  # Does the player change the possible actions?
    }

    def __init__(self):
        super().__init__()
        self.strategy_counter = 0

    def strategy(self, opponent):
        if not opponent.history:
            return axl.Action.C  # Start with cooperation
        else:
            # Switch to defect after a certain number of rounds
            if self.strategy_counter >= 200:
                return axl.Action.D
            else:
                # Cooperate if the opponent cooperated last round, else defect
                return opponent.history[-1]
        # Introduce randomness to avoid predictable patterns
        if self._random.random() < 0.1:
            return axl.Action.D
        else:
            return self.strategy(opponent)

    def receive_opponent_history(self, opponent):
        self.strategy_counter += 1
