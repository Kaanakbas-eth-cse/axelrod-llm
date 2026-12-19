import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # Get the opponent's last two moves
        opponent_last_two = opponent.history[-2:]
        
        # If the opponent has been playing C/C or C/D, 
        # mirror their previous move
        if len(opponent_last_two) == 2 and opponent_last_two == [ax.Action.C, ax.Action.C]:
            return ax.Action.C
        elif len(opponent_last_two) == 2 and opponent_last_two == [ax.Action.C, ax.Action.D]:
            return ax.Action.D
        # If the opponent has been playing D/D, play D
        elif len(opponent_last_two) == 2 and opponent_last_two == [ax.Action.D, ax.Action.D]:
            return ax.Action.D
        # If the opponent has just started playing, cooperate
        elif len(opponent.history) == 1:
            return ax.Action.C
        # Otherwise, play randomly
        else:
            return ax.Action.C if self._random.random() < 0.5 else ax.Action.D
