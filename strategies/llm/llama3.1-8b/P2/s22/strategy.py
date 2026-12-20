import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # Tit-for-Tat: Mirror opponent's previous move
        if len(opponent.history) > 0:
            last_opponent_move = opponent.history[-1]
        else:
            last_opponent_move = ax.Action.C  # Initial opponent move is assumed C

        # Mirror last opponent move
        if last_opponent_move == ax.Action.C:
            return ax.Action.C  # Cooperate if opponent cooperated last round
        else:
            return ax.Action.D  # Defect if opponent defected last round

        # Randomize strategy to avoid perfect tit-for-tat
        if self._random.random() < 0.01:
            return ax.Action.C if self._random.random() < 0.5 else ax.Action.D
